<template>
  <div class="recipe-detail">
    <n-card :title="recipe?.name" v-if="recipe">
      <template #header-extra>
        <n-tag :type="recipe.is_favorite ? 'warning' : 'default'" size="large">
          {{ recipe.is_favorite ? '⭐ 已收藏' : '☆ 收藏' }}
        </n-tag>
      </template>

      <n-grid cols="3" x-gap="16">
        <n-grid-item :span="2">
          <n-space vertical>
            <n-descriptions title="基本信息" bordered>
              <n-descriptions-item label="分类">{{ recipe.category }}</n-descriptions-item>
              <n-descriptions-item label="难度">
                <n-tag :type="getDifficultyType(recipe.difficulty)">
                  {{ getDifficultyText(recipe.difficulty) }}
                </n-tag>
              </n-descriptions-item>
              <n-descriptions-item label="准备时间">{{ recipe.prep_time }} 分钟</n-descriptions-item>
              <n-descriptions-item label="烹饪时间">{{ recipe.cook_time }} 分钟</n-descriptions-item>
              <n-descriptions-item label="份数">{{ recipe.servings }} 人份</n-descriptions-item>
            </n-descriptions>

            <n-divider />

            <div>
              <h3>食材清单</h3>
              <n-table :data="recipe.recipe_ingredients || []" :single-line="false">
                <thead>
                  <tr>
                    <th>食材</th>
                    <th>数量</th>
                    <th>单位</th>
                    <th>备注</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="ing in recipe.recipe_ingredients" :key="ing.id">
                    <td>{{ ing.ingredient?.name }}</td>
                    <td>{{ ing.quantity }}</td>
                    <td>{{ ing.unit }}</td>
                    <td>{{ ing.notes || '-' }}</td>
                  </tr>
                </tbody>
              </n-table>
            </div>

            <n-divider />

            <div>
              <h3>制作步骤</h3>
              <n-timeline>
                <n-timeline-item
                  v-for="step in recipe.steps"
                  :key="step.id"
                  :time="`步骤 ${step.order}`"
                  :content="step.description"
                  type="success"
                />
              </n-timeline>
            </div>
          </n-space>
        </n-grid-item>

        <n-grid-item>
          <n-space vertical>
            <n-card title="营养信息" size="small">
              <n-space vertical>
                <div class="nutrition-item">
                  <span class="label">🔥 卡路里</span>
                  <span class="value">{{ recipe.calories || 0 }} kcal</span>
                </div>
                <div class="nutrition-item">
                  <span class="label">🥩 蛋白质</span>
                  <span class="value">{{ recipe.protein?.toFixed(1) || 0 }} g</span>
                </div>
                <div class="nutrition-item">
                  <span class="label">🧈 脂肪</span>
                  <span class="value">{{ recipe.fat?.toFixed(1) || 0 }} g</span>
                </div>
                <div class="nutrition-item">
                  <span class="label">🍚 碳水化合物</span>
                  <span class="value">{{ recipe.carbohydrates?.toFixed(1) || 0 }} g</span>
                </div>
              </n-space>
            </n-card>

            <n-card title="操作" size="small">
              <n-space vertical>
                <n-button type="primary" block @click="toggleFavorite">
                  {{ recipe.is_favorite ? '取消收藏' : '收藏此菜谱' }}
                </n-button>
                <n-button block @click="router.back()">返回</n-button>
              </n-space>
            </n-card>
          </n-space>
        </n-grid-item>
      </n-grid>
    </n-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { recipeApi } from '@/api/requests'
import { useMessage } from 'naive-ui'

const message = useMessage()
const route = useRoute()
const router = useRouter()

const recipe = ref<any>(null)

const getDifficultyType = (difficulty: string) => {
  const types: Record<string, any> = {
    easy: 'success',
    medium: 'warning',
    hard: 'error',
  }
  return types[difficulty] || 'default'
}

const getDifficultyText = (difficulty: string) => {
  const texts: Record<string, string> = {
    easy: '简单',
    medium: '中等',
    hard: '困难',
  }
  return texts[difficulty] || difficulty
}

const loadRecipe = async () => {
  try {
    const id = Number(route.params.id)
    const data = await recipeApi.get(id)
    recipe.value = data
  } catch (error) {
    message.error('加载失败')
  }
}

const toggleFavorite = async () => {
  if (!recipe.value) return
  try {
    await recipeApi.toggleFavorite(recipe.value.id)
    recipe.value.is_favorite = !recipe.value.is_favorite
    message.success(recipe.value.is_favorite ? '已收藏' : '已取消收藏')
  } catch (error) {
    message.error('操作失败')
  }
}

onMounted(() => {
  loadRecipe()
})
</script>

<style scoped>
.recipe-detail {
  padding: 20px;
}

.nutrition-item {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid #eee;
}

.nutrition-item:last-child {
  border-bottom: none;
}

.nutrition-item .label {
  color: #666;
}

.nutrition-item .value {
  font-weight: bold;
  color: #18a058;
}

h3 {
  margin: 16px 0 8px;
  color: #333;
}
</style>
