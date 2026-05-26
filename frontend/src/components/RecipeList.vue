<template>
  <div class="recipe-list">
    <n-input
      v-model:value="searchQuery"
      placeholder="搜索菜谱..."
      clearable
      style="margin-bottom: 12px;"
    >
      <template #prefix>🔍</template>
    </n-input>
    
    <n-grid cols="2" x-gap="12" y-gap="12">
      <n-grid-item v-for="recipe in filteredRecipes" :key="recipe.id">
        <n-card
          size="small"
          hoverable
          class="recipe-item"
          @click="$emit('select', recipe)"
        >
          <div class="recipe-name">{{ recipe.name }}</div>
          <n-space>
            <n-tag size="small">{{ recipe.category }}</n-tag>
            <n-tag size="small" :type="getDifficultyType(recipe.difficulty)">
              {{ getDifficultyText(recipe.difficulty) }}
            </n-tag>
          </n-space>
        </n-card>
      </n-grid-item>
    </n-grid>
    
    <n-empty v-if="filteredRecipes.length === 0" description="暂无菜谱" />
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

interface Recipe {
  id: number
  name: string
  category: string
  difficulty: string
}

const props = defineProps<{
  recipes: Recipe[]
}>()

defineEmits<{
  select: [recipe: Recipe]
}>()

const searchQuery = ref('')

const filteredRecipes = computed(() => {
  if (!searchQuery.value) return props.recipes
  return props.recipes.filter(r => 
    r.name.toLowerCase().includes(searchQuery.value.toLowerCase())
  )
})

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
</script>

<style scoped>
.recipe-list {
  max-height: 400px;
  overflow-y: auto;
}

.recipe-item {
  cursor: pointer;
  transition: all 0.3s;
}

.recipe-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0,0,0,0.1);
}

.recipe-name {
  font-weight: bold;
  margin-bottom: 8px;
}
</style>
