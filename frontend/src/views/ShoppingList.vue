<template>
  <div class="shopping-page">
    <div class="header">
      <n-space>
        <n-button type="primary" @click="createNewList">
          <template #icon>➕</template>
          新建清单
        </n-button>
        <n-button @click="loadActiveLists">
          <template #icon>🔄</template>
          刷新
        </n-button>
      </n-space>
    </div>

    <n-grid cols="2" x-gap="16" y-gap="16">
      <n-grid-item v-for="list in shoppingLists" :key="list.id">
        <n-card :title="list.title" class="shopping-list-card">
          <template #header-extra>
            <n-tag :type="getStatusType(list.status)">
              {{ getStatusText(list.status) }}
            </n-tag>
          </template>

          <div class="progress-info">
            <n-progress
              type="line"
              :percentage="list.progress?.percentage || 0"
              :status="list.status === 'completed' ? 'success' : 'default'"
            />
            <div class="progress-text">
              已完成 {{ list.progress?.purchased || 0 }}/{{ list.progress?.total || 0 }} 项
            </div>
          </div>

          <n-divider />

          <div class="items-list">
            <n-space vertical>
              <div
                v-for="item in list.items?.slice(0, 5)"
                :key="item.id"
                class="item-row"
              >
                <n-checkbox
                  :checked="item.purchased"
                  @update:checked="toggleItem(list.id, item.id)"
                >
                  <span :class="{ purchased: item.purchased }">
                    {{ item.ingredient?.name }} × {{ item.quantity }}{{ item.unit }}
                  </span>
                </n-checkbox>
              </div>
              <div v-if="list.items?.length > 5" class="more-items">
                还有 {{ list.items.length - 5 }} 项...
              </div>
            </n-space>
          </div>

          <n-divider />

          <div class="footer">
            <n-space justify="space-between">
              <div class="price-info">
                <span class="label">预估：</span>
                <span class="price">¥{{ list.estimated_total?.toFixed(2) || '0.00' }}</span>
              </div>
              <n-space>
                <n-button
                  v-if="list.status !== 'completed'"
                  type="success"
                  @click="completeList(list.id)"
                >
                  完成
                </n-button>
                <n-button @click="viewDetail(list.id)">详情</n-button>
              </n-space>
            </n-space>
          </div>
        </n-card>
      </n-grid-item>
    </n-grid>

    <n-empty v-if="shoppingLists.length === 0" description="暂无采购清单" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { shoppingApi } from '@/api/requests'
import { useMessage } from 'naive-ui'

const message = useMessage()

interface ShoppingItem {
  id: number
  ingredient: any
  quantity: number
  unit: string
  purchased: boolean
}

interface ShoppingList {
  id: number
  title: string
  status: string
  estimated_total: number
  items: ShoppingItem[]
  progress?: {
    total: number
    purchased: number
    percentage: number
  }
}

const shoppingLists = ref<ShoppingList[]>([])

const getStatusType = (status: string) => {
  const types: Record<string, any> = {
    pending: 'warning',
    in_progress: 'info',
    completed: 'success',
  }
  return types[status] || 'default'
}

const getStatusText = (status: string) => {
  const texts: Record<string, string> = {
    pending: '待采购',
    in_progress: '采购中',
    completed: '已完成',
  }
  return texts[status] || status
}

const loadActiveLists = async () => {
  try {
    const data = await shoppingApi.active()
    shoppingLists.value = data || []
  } catch (error) {
    message.error('加载失败')
  }
}

const toggleItem = async (listId: number, itemId: number) => {
  try {
    await shoppingApi.toggleItem(listId, itemId)
    loadActiveLists()
  } catch (error) {
    message.error('更新失败')
  }
}

const completeList = async (id: number) => {
  try {
    await shoppingApi.complete(id)
    message.success('已完成')
    loadActiveLists()
  } catch (error) {
    message.error('操作失败')
  }
}

const createNewList = () => {
  message.info('新建清单功能开发中')
}

const viewDetail = (id: number) => {
  message.info('查看详情功能开发中')
}

onMounted(() => {
  loadActiveLists()
})
</script>

<style scoped>
.shopping-page {
  padding: 20px;
}

.header {
  margin-bottom: 20px;
}

.shopping-list-card {
  border-radius: 12px;
}

.progress-info {
  margin-top: 12px;
}

.progress-text {
  margin-top: 8px;
  text-align: center;
  color: #666;
  font-size: 14px;
}

.items-list {
  min-height: 150px;
}

.item-row {
  padding: 4px 0;
}

.item-row .purchased {
  text-decoration: line-through;
  color: #999;
}

.more-items {
  text-align: center;
  color: #999;
  font-size: 12px;
  padding: 8px 0;
}

.footer {
  margin-top: 12px;
}

.price-info {
  font-size: 14px;
}

.price-info .price {
  font-weight: bold;
  color: #18a058;
  font-size: 18px;
}
</style>
