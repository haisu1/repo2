<template>
  <div class="inventory-page">
    <div class="header">
      <n-space>
        <n-input
          v-model:value="searchQuery"
          placeholder="搜索食材..."
          style="width: 300px"
          clearable
          @input="handleSearch"
        >
          <template #prefix>🔍</template>
        </n-input>
        
        <n-select
          v-model:value="locationFilter"
          :options="locationOptions"
          placeholder="存储位置"
          style="width: 150px"
          clearable
        />
        
        <n-button type="primary" @click="showAddModal = true">
          <template #icon>➕</template>
          添加库存
        </n-button>
      </n-space>
    </div>

    <n-grid cols="4" x-gap="16" y-gap="16" class="stats-grid">
      <n-grid-item>
        <n-statistic label="总库存">
          <template #prefix>🏪</template>
          {{ summary.total_items }}
        </n-statistic>
      </n-grid-item>
      <n-grid-item>
        <n-statistic label="即将过期">
          <template #prefix>⚠️</template>
          <n-tag type="warning">{{ summary.expiring_soon }}</n-tag>
        </n-statistic>
      </n-grid-item>
      <n-grid-item>
        <n-statistic label="已过期">
          <template #prefix>❌</template>
          <n-tag type="error">{{ summary.expired }}</n-tag>
        </n-statistic>
      </n-grid-item>
    </n-grid>

    <n-card title="库存列表" style="margin-top: 16px;">
      <n-table :data="inventoryItems" :pagination="{ pageSize: 20 }">
        <thead>
          <tr>
            <th>食材</th>
            <th>数量</th>
            <th>单位</th>
            <th>购买日期</th>
            <th>过期日期</th>
            <th>存储位置</th>
            <th>状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in inventoryItems" :key="item.id">
            <td>{{ item.ingredient?.name }}</td>
            <td>{{ item.quantity }}</td>
            <td>{{ item.unit }}</td>
            <td>{{ item.purchase_date }}</td>
            <td>{{ item.expiry_date }}</td>
            <td>{{ getLocationText(item.storage_location) }}</td>
            <td>
              <n-tag :type="getStatusType(item)">
                {{ getStatusText(item) }}
              </n-tag>
            </td>
          </tr>
        </tbody>
      </n-table>
    </n-card>

    <n-modal v-model:show="showAddModal" preset="dialog" title="添加库存" style="width: 500px;">
      <n-form label-placement="top">
        <n-form-item label="食材">
          <n-select 
            v-model:value="newInventory.ingredient_id"
            :options="ingredientOptions"
            placeholder="选择食材"
            filterable
          />
        </n-form-item>
        <n-space>
          <n-form-item label="数量">
            <n-input-number v-model:value="newInventory.quantity" :min="0" />
          </n-form-item>
          <n-form-item label="单位">
            <n-input v-model:value="newInventory.unit" />
          </n-form-item>
        </n-space>
        <n-space>
          <n-form-item label="购买日期">
            <n-date-picker v-model:value="newInventory.purchase_date" type="date" />
          </n-form-item>
          <n-form-item label="过期日期">
            <n-date-picker v-model:value="newInventory.expiry_date" type="date" />
          </n-form-item>
        </n-space>
        <n-form-item label="存储位置">
          <n-select v-model:value="newInventory.storage_location" :options="locationOptions" />
        </n-form-item>
      </n-form>
      <template #action>
        <n-button @click="showAddModal = false">取消</n-button>
        <n-button type="primary" @click="addInventory">添加</n-button>
      </template>
    </n-modal>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { inventoryApi, ingredientApi } from '@/api/requests'
import { useMessage } from 'naive-ui'

const message = useMessage()

const inventoryItems = ref<any[]>([])
const searchQuery = ref('')
const locationFilter = ref<string | null>(null)
const showAddModal = ref(false)
const ingredientOptions = ref<any[]>([])

const summary = ref({
  total_items: 0,
  expiring_soon: 0,
  expired: 0,
})

const newInventory = ref({
  ingredient_id: null as number | null,
  quantity: 0,
  unit: '',
  purchase_date: Date.now(),
  expiry_date: Date.now() + 7 * 24 * 60 * 60 * 1000,
  storage_location: 'fridge',
})

const locationOptions = [
  { label: '冷藏室', value: 'fridge' },
  { label: '冷冻室', value: 'freezer' },
  { label: '储藏室', value: 'pantry' },
  { label: '台面', value: 'counter' },
]

const getLocationText = (location: string) => {
  const texts: Record<string, string> = {
    fridge: '冷藏室',
    freezer: '冷冻室',
    pantry: '储藏室',
    counter: '台面',
  }
  return texts[location] || location
}

const getStatusType = (item: any) => {
  if (item.is_expired) return 'error'
  if (item.days_until_expiry <= 3) return 'warning'
  return 'success'
}

const getStatusText = (item: any) => {
  if (item.is_expired) return '已过期'
  if (item.days_until_expiry <= 3) return `即将过期 (${item.days_until_expiry}天)`
  return '新鲜'
}

const loadInventory = async () => {
  try {
    const [itemsData, summaryData]: any[] = await Promise.all([
      inventoryApi.list(),
      inventoryApi.summary(),
    ])
    inventoryItems.value = itemsData || []
    summary.value = summaryData || {}
  } catch (error) {
    message.error('加载失败')
  }
}

const loadIngredients = async () => {
  try {
    const data: any = await ingredientApi.list()
    ingredientOptions.value = (data || []).map((ing: any) => ({
      label: ing.name,
      value: ing.id
    }))
  } catch (error) {
    console.error('加载食材失败', error)
  }
}

const addInventory = async () => {
  try {
    if (!newInventory.value.ingredient_id) {
      message.warning('请选择食材')
      return
    }
    
    const ingredient = ingredientOptions.value.find(
      opt => opt.value === newInventory.value.ingredient_id
    )
    
    await inventoryApi.create({
      ingredient_id: newInventory.value.ingredient_id,
      quantity: newInventory.value.quantity,
      unit: newInventory.value.unit || 'g',
      purchase_date: new Date(newInventory.value.purchase_date).toISOString().split('T')[0],
      expiry_date: new Date(newInventory.value.expiry_date).toISOString().split('T')[0],
      storage_location: newInventory.value.storage_location,
    })
    
    message.success('添加成功')
    showAddModal.value = false
    
    // 重置表单
    newInventory.value = {
      ingredient_id: null,
      quantity: 0,
      unit: '',
      purchase_date: Date.now(),
      expiry_date: Date.now() + 7 * 24 * 60 * 60 * 1000,
      storage_location: 'fridge',
    }
    
    loadInventory()
  } catch (error) {
    message.error('添加失败')
  }
}

const handleSearch = () => {
  loadInventory()
}

onMounted(() => {
  loadInventory()
  loadIngredients()
})
</script>

<style scoped>
.inventory-page {
  padding: 20px;
}

.header {
  margin-bottom: 20px;
}

.stats-grid {
  margin-bottom: 16px;
}
</style>
