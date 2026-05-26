<template>
  <div class="recipes-page">
    <div class="header">
      <n-space>
        <n-input
          v-model:value="searchQuery"
          placeholder="搜索菜谱..."
          style="width: 300px"
          clearable
          @input="handleSearch"
        >
          <template #prefix>🔍</template>
        </n-input>
        
        <n-select
          v-model:value="categoryFilter"
          :options="categoryOptions"
          placeholder="分类"
          style="width: 150px"
          clearable
          @update:value="handleFilter"
        />
        
        <n-select
          v-model:value="difficultyFilter"
          :options="difficultyOptions"
          placeholder="难度"
          style="width: 120px"
          clearable
          @update:value="handleFilter"
        />
        
        <n-button type="primary" @click="showCreateModal = true">
          <template #icon>➕</template>
          新建菜谱
        </n-button>
        
        <n-button @click="loadRandomRecipe">
          <template #icon>🎲</template>
          随机推荐
        </n-button>
      </n-space>
    </div>

    <n-grid cols="3" x-gap="16" y-gap="16" class="recipe-grid">
      <n-grid-item v-for="recipe in recipes" :key="recipe.id">
        <n-card
          :title="recipe.name"
          hoverable
          class="recipe-card"
          @click="router.push(`/recipes/${recipe.id}`)"
        >
          <template #header-extra>
            <n-tag :type="recipe.is_favorite ? 'warning' : 'default'">
              {{ recipe.is_favorite ? '⭐' : '☆' }}
            </n-tag>
          </template>
          
          <div class="recipe-content">
            <p class="description">{{ recipe.description }}</p>
            
            <n-space class="recipe-meta">
              <n-tag size="small">{{ recipe.category }}</n-tag>
              <n-tag :type="getDifficultyType(recipe.difficulty)" size="small">
                {{ getDifficultyText(recipe.difficulty) }}
              </n-tag>
            </n-space>
            
            <n-divider />
            
            <n-space class="recipe-time">
              <div class="time-item">
                <span class="label">准备</span>
                <span class="value">{{ recipe.prep_time }}分钟</span>
              </div>
              <div class="time-item">
                <span class="label">烹饪</span>
                <span class="value">{{ recipe.cook_time }}分钟</span>
              </div>
              <div class="time-item">
                <span class="label">份数</span>
                <span class="value">{{ recipe.servings }}人</span>
              </div>
            </n-space>
            
            <div class="nutrition-info" v-if="recipe.calories">
              <n-tag type="info" size="small">🔥 {{ recipe.calories }} kcal</n-tag>
              <n-tag type="success" size="small">🥩 {{ recipe.protein?.toFixed(1) }}g 蛋白质</n-tag>
            </div>
          </div>
          
          <template #action>
            <n-space justify="space-between">
              <n-button text type="primary" @click.stop="toggleFavorite(recipe)">
                {{ recipe.is_favorite ? '取消收藏' : '收藏' }}
              </n-button>
              <n-button text type="error" @click.stop="deleteRecipe(recipe.id)">
                删除
              </n-button>
            </n-space>
          </template>
        </n-card>
      </n-grid-item>
    </n-grid>

    <n-modal v-model:show="showCreateModal" preset="dialog" title="新建菜谱" style="width: 600px;">
      <n-form
        ref="formRef"
        :model="newRecipe"
        label-placement="top"
        label-width="100"
      >
        <n-form-item label="名称" required>
          <n-input v-model:value="newRecipe.name" placeholder="输入菜谱名称" />
        </n-form-item>
        
        <n-form-item label="描述" required>
          <n-input
            v-model:value="newRecipe.description"
            type="textarea"
            placeholder="描述这道菜"
            :rows="3"
          />
        </n-form-item>
        
        <n-form-item label="分类">
          <n-select v-model:value="newRecipe.category_id" :options="categoryOptions" />
        </n-form-item>
        
        <n-form-item label="难度">
          <n-select v-model:value="newRecipe.difficulty" :options="difficultyOptions" />
        </n-form-item>
        
        <n-space>
          <n-form-item label="准备时间 (分钟)">
            <n-input-number v-model:value="newRecipe.prep_time" :min="0" />
          </n-form-item>
          
          <n-form-item label="烹饪时间 (分钟)">
            <n-input-number v-model:value="newRecipe.cook_time" :min="0" />
          </n-form-item>
          
          <n-form-item label="份数">
            <n-input-number v-model:value="newRecipe.servings" :min="1" />
          </n-form-item>
        </n-space>
      </n-form>
      
      <template #action>
        <n-button @click="showCreateModal = false">取消</n-button>
        <n-button type="primary" @click="createRecipe">创建</n-button>
      </template>
    </n-modal>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { recipeApi } from '@/api/requests'
import { useMessage } from 'naive-ui'

const message = useMessage()
const router = useRouter()

interface Recipe {
  id: number
  name: string
  description: string
  category: string
  category_id?: number
  difficulty: string
  prep_time: number
  cook_time: number
  servings: number
  calories?: number
  is_favorite: boolean
}

const recipes = ref<Recipe[]>([])
const searchQuery = ref('')
const categoryFilter = ref<number | null>(null)
const difficultyFilter = ref<string | null>(null)
const showCreateModal = ref(false)

const newRecipe = ref({
  name: '',
  description: '',
  category_id: null as number | null,
  difficulty: 'medium',
  prep_time: 30,
  cook_time: 30,
  servings: 4,
})

const categoryOptions = ref([
  { label: '中式菜肴', value: 1 },
  { label: '西式菜肴', value: 2 },
  { label: '日韩料理', value: 3 },
  { label: '汤品', value: 4 },
  { label: '主食', value: 5 },
  { label: '甜点', value: 6 },
])

const difficultyOptions = [
  { label: '简单', value: 'easy' },
  { label: '中等', value: 'medium' },
  { label: '困难', value: 'hard' },
]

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

const loadRecipes = async () => {
  try {
    const params: any = {}
    if (categoryFilter.value) params.category = categoryFilter.value
    if (difficultyFilter.value) params.difficulty = difficultyFilter.value
    if (searchQuery.value) params.search = searchQuery.value
    
    const data = await recipeApi.list(params)
    recipes.value = data
  } catch (error) {
    message.error('加载菜谱失败')
  }
}

const handleSearch = () => {
  loadRecipes()
}

const handleFilter = () => {
  loadRecipes()
}

const loadRandomRecipe = async () => {
  try {
    const recipe = await recipeApi.random()
    if (recipe) {
      router.push(`/recipes/${recipe.id}`)
    }
  } catch (error) {
    message.error('加载失败')
  }
}

const toggleFavorite = async (recipe: Recipe) => {
  try {
    await recipeApi.toggleFavorite(recipe.id)
    recipe.is_favorite = !recipe.is_favorite
    message.success(recipe.is_favorite ? '已收藏' : '已取消收藏')
  } catch (error) {
    message.error('操作失败')
  }
}

const deleteRecipe = async (id: number) => {
  try {
    await recipeApi.delete(id)
    recipes.value = recipes.value.filter(r => r.id !== id)
    message.success('删除成功')
  } catch (error) {
    message.error('删除失败')
  }
}

const createRecipe = async () => {
  try {
    await recipeApi.create(newRecipe.value)
    message.success('创建成功')
    showCreateModal.value = false
    loadRecipes()
  } catch (error) {
    message.error('创建失败')
  }
}

onMounted(() => {
  loadRecipes()
})
</script>

<style scoped>
.recipes-page {
  padding: 20px;
}

.header {
  margin-bottom: 20px;
}

.recipe-grid {
  margin-top: 16px;
}

.recipe-card {
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s;
}

.recipe-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 16px rgba(0,0,0,0.1);
}

.recipe-content {
  min-height: 150px;
}

.description {
  color: #666;
  font-size: 14px;
  margin-bottom: 12px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.recipe-meta {
  margin-bottom: 8px;
}

.recipe-time {
  display: flex;
  justify-content: space-around;
  padding: 8px 0;
}

.time-item {
  text-align: center;
}

.time-item .label {
  display: block;
  font-size: 12px;
  color: #999;
}

.time-item .value {
  display: block;
  font-size: 14px;
  font-weight: bold;
  color: #333;
}

.nutrition-info {
  margin-top: 8px;
  display: flex;
  gap: 8px;
}
</style>
