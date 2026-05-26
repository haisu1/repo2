<template>
  <div class="analytics-page">
    <n-grid cols="2" x-gap="16" y-gap="16">
      <n-grid-item>
        <n-card title="浪费趋势">
          <div class="chart-container">
            <Line :data="wasteTrendData" :options="chartOptions" />
          </div>
        </n-card>
      </n-grid-item>

      <n-grid-item>
        <n-card title="浪费原因分布">
          <div class="chart-container">
            <Pie :data="wasteReasonData" :options="chartOptions" />
          </div>
        </n-card>
      </n-grid-item>
    </n-grid>

    <n-grid cols="3" x-gap="16" y-gap="16" style="margin-top: 16px;">
      <n-grid-item>
        <n-card title="本月浪费成本">
          <n-statistic>
            <template #prefix>💸</template>
            ¥{{ wasteStats.total_cost?.toFixed(2) || '0.00' }}
            <template #suffix>
              <n-tag :type="wasteStats.change_percentage > 0 ? 'error' : 'success'">
                {{ wasteStats.change_percentage > 0 ? '↑' : '↓' }} {{ Math.abs(wasteStats.change_percentage || 0).toFixed(1) }}%
              </n-tag>
            </template>
          </n-statistic>
        </n-card>
      </n-grid-item>

      <n-grid-item>
        <n-card title="预算使用">
          <n-space vertical>
            <n-progress
              type="dashboard"
              :percentage="budgetUsage"
              :color="budgetColor"
            />
            <div class="budget-text">
              ¥{{ budgetOverview.actual?.toFixed(2) }} / ¥{{ budgetOverview.budget?.toFixed(2) }}
            </div>
          </n-space>
        </n-card>
      </n-grid-item>

      <n-grid-item>
        <n-card title="浪费最多的食材">
          <n-space vertical>
            <div
              v-for="(item, index) in topWasted"
              :key="index"
              class="wasted-item"
            >
              <span class="rank">{{ index + 1 }}</span>
              <span class="name">{{ item.ingredient__name }}</span>
              <span class="cost">¥{{ item.total_cost?.toFixed(2) }}</span>
            </div>
          </n-space>
        </n-card>
      </n-grid-item>
    </n-grid>

    <n-card title="详细浪费记录" style="margin-top: 16px;">
      <n-table :data="wasteLogs" :pagination="{ pageSize: 10 }">
        <thead>
          <tr>
            <th>日期</th>
            <th>食材</th>
            <th>数量</th>
            <th>原因</th>
            <th>成本损失</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="log in wasteLogs" :key="log.id">
            <td>{{ log.waste_date }}</td>
            <td>{{ log.ingredient?.name }}</td>
            <td>{{ log.quantity }} {{ log.unit }}</td>
            <td>{{ log.reason_display }}</td>
            <td>¥{{ log.cost?.toFixed(2) }}</td>
          </tr>
        </tbody>
      </n-table>
    </n-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { analyticsApi } from '@/api/requests'
import { useMessage } from 'naive-ui'
import { Line, Pie } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js'

const message = useMessage()

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
)

const wasteStats = ref<any>({})
const wasteTrends = ref<any[]>([])
const topWasted = ref<any[]>([])
const wasteLogs = ref<any[]>([])
const budgetOverview = ref<any>({})

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
}

const wasteTrendData = computed(() => {
  const labels = wasteTrends.value.map(t => t.month)
  const data = wasteTrends.value.map(t => t.total_cost || 0)
  
  return {
    labels,
    datasets: [
      {
        label: '浪费成本 (¥)',
        data,
        borderColor: '#d03050',
        backgroundColor: 'rgba(208, 48, 80, 0.1)',
        tension: 0.4,
      },
    ],
  }
})

const wasteReasonData = computed(() => {
  const reasons = wasteStats.value.by_reason || []
  const labels = reasons.map(r => {
    const texts: Record<string, string> = {
      expired: '过期',
      spoiled: '变质',
      damaged: '损坏',
      leftover: '剩余',
      other: '其他',
    }
    return texts[r.reason] || r.reason
  })
  const data = reasons.map(r => r.total_cost || 0)
  
  return {
    labels,
    datasets: [
      {
        data,
        backgroundColor: [
          '#18a058',
          '#f0a020',
          '#d03050',
          '#2080f0',
          '#999',
        ],
      },
    ],
  }
})

const budgetUsage = computed(() => {
  if (!budgetOverview.value.budget) return 0
  return Math.min(100, Math.round((budgetOverview.value.actual / budgetOverview.value.budget) * 100))
})

const budgetColor = computed(() => {
  if (budgetUsage.value > 90) return '#d03050'
  if (budgetUsage.value > 70) return '#f0a020'
  return '#18a058'
})

const loadAnalytics = async () => {
  try {
    const [wasteStatsData, trendsData, budgetData] = await Promise.all([
      analyticsApi.wasteStats(),
      analyticsApi.wasteTrends(),
      analyticsApi.budgetOverview(),
    ])
    
    wasteStats.value = wasteStatsData || {}
    wasteTrends.value = trendsData || []
    topWasted.value = wasteStatsData?.top_wasted_ingredients || []
    budgetOverview.value = budgetData || {}
  } catch (error) {
    message.error('加载数据失败')
  }
}

const loadWasteLogs = async () => {
  try {
    // 这里需要后端添加列表接口
    wasteLogs.value = []
  } catch (error) {
    console.error('加载浪费记录失败', error)
  }
}

onMounted(() => {
  loadAnalytics()
  loadWasteLogs()
})
</script>

<style scoped>
.analytics-page {
  padding: 20px;
}

.chart-container {
  height: 300px;
}

.budget-text {
  text-align: center;
  margin-top: 8px;
  color: #666;
}

.wasted-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px 0;
  border-bottom: 1px solid #eee;
}

.wasted-item:last-child {
  border-bottom: none;
}

.rank {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: #f0f0f0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: bold;
}

.name {
  flex: 1;
}

.cost {
  font-weight: bold;
  color: #d03050;
}
</style>
