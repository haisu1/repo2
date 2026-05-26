<template>
  <div class="dashboard">
    <n-grid cols="4" x-gap="16" y-gap="16" class="stats-grid">
      <n-grid-item v-for="stat in stats" :key="stat.title">
        <n-card :title="stat.title" size="small" class="stat-card">
          <div class="stat-value">
            <span class="icon">{{ stat.icon }}</span>
            <span class="value">{{ stat.value }}</span>
          </div>
          <div class="stat-desc">{{ stat.description }}</div>
        </n-card>
      </n-grid-item>
    </n-grid>

    <n-grid cols="2" x-gap="16" y-gap="16" class="content-grid" style="margin-top: 16px;">
      <n-grid-item>
        <n-card title="库存预警" size="small">
          <n-space vertical>
            <n-alert type="warning" v-if="inventory.expiring_soon > 0">
              有 {{ inventory.expiring_soon }} 项食材即将过期
            </n-alert>
            <n-alert type="error" v-if="inventory.expired > 0">
              有 {{ inventory.expired }} 项食材已过期
            </n-alert>
            <n-alert type="success" v-if="inventory.expiring_soon === 0 && inventory.expired === 0">
              库存状态良好 ✓
            </n-alert>
          </n-space>
        </n-card>
      </n-grid-item>
      
      <n-grid-item>
        <n-card title="本月预算" size="small">
          <template #header-extra>
            <n-button text type="primary" @click="router.push('/analytics')">查看详情</n-button>
          </template>
          <div class="budget-info">
            <n-progress 
              type="dashboard" 
              :percentage="budgetPercentage"
              :color="budgetColor"
            />
            <div class="budget-details">
              <div>已使用：¥{{ budget.actual?.toFixed(2) || '0.00' }}</div>
              <div>总预算：¥{{ budget.budget?.toFixed(2) || '0.00' }}</div>
            </div>
          </div>
        </n-card>
      </n-grid-item>
    </n-grid>

    <n-card title="快捷操作" size="small" style="margin-top: 16px;">
      <n-space>
        <n-button type="primary" @click="router.push('/recipes')">
          <template #icon>📖</template>
          浏览菜谱
        </n-button>
        <n-button type="info" @click="router.push('/weekly-menu')">
          <template #icon>📅</template>
          规划菜单
        </n-button>
        <n-button type="success" @click="router.push('/shopping')">
          <template #icon>🛒</template>
          采购清单
        </n-button>
        <n-button type="warning" @click="router.push('/inventory')">
          <template #icon>🏪</template>
          管理库存
        </n-button>
      </n-space>
    </n-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { analyticsApi, inventoryApi, shoppingApi } from '@/api/requests'

const router = useRouter()

const stats = ref([
  { title: '菜谱总数', icon: '📖', value: 0, description: '道' },
  { title: '收藏菜谱', icon: '⭐', value: 0, description: '道' },
  { title: '库存项目', icon: '🏪', value: 0, description: '项' },
  { title: '活跃清单', icon: '🛒', value: 0, description: '个' },
])

const inventory = ref({
  total: 0,
  expiring_soon: 0,
  expired: 0,
})

const budget = ref({
  budget: 0,
  actual: 0,
})

const budgetPercentage = computed(() => {
  if (!budget.value.budget) return 0
  return Math.min(100, Math.round((budget.value.actual / budget.value.budget) * 100))
})

const budgetColor = computed(() => {
  if (budgetPercentage.value > 90) return '#d03050'
  if (budgetPercentage.value > 70) return '#f0a020'
  return '#18a058'
})

onMounted(async () => {
  try {
    const [dashboardData, invData, shoppingData] = await Promise.all([
      analyticsApi.dashboard(),
      inventoryApi.summary(),
      shoppingApi.stats(),
    ])
    
    if (dashboardData) {
      stats.value[0].value = dashboardData.recipes?.total || 0
      stats.value[1].value = dashboardData.recipes?.favorites || 0
      stats.value[2].value = dashboardData.inventory?.total || 0
      stats.value[3].value = dashboardData.shopping?.active_lists || 0
      
      inventory.value = dashboardData.inventory || {}
      budget.value = {
        budget: shoppingData.monthly_budget || 0,
        actual: shoppingData.monthly_actual || 0,
      }
    }
    
    if (invData) {
      inventory.value = invData
    }
  } catch (error) {
    console.error('加载数据失败:', error)
  }
})
</script>

<style scoped>
.dashboard {
  padding: 20px;
}

.stats-grid {
  margin-bottom: 16px;
}

.stat-card {
  border-radius: 12px;
}

.stat-value {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-top: 8px;
}

.stat-value .icon {
  font-size: 32px;
}

.stat-value .value {
  font-size: 28px;
  font-weight: bold;
  color: #18a058;
}

.stat-desc {
  margin-top: 4px;
  color: #666;
  font-size: 12px;
}

.content-grid {
  min-height: 200px;
}

.budget-info {
  display: flex;
  align-items: center;
  gap: 20px;
}

.budget-details {
  flex: 1;
}

.budget-details div {
  margin: 4px 0;
  color: #666;
}
</style>
