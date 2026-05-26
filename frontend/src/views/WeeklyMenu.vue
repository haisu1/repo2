<template>
  <div class="weekly-menu">
    <div class="header">
      <n-space>
        <n-button @click="changeWeek(-1)">◀ 上周</n-button>
        <n-space align="center">
          <span class="week-title">{{ currentYear }}年 第{{ currentWeek }}周</span>
        </n-space>
        <n-button @click="changeWeek(1)">下周 ▶</n-button>
        <n-button type="primary" @click="goToCurrentWeek">回到本周</n-button>
        <n-button type="success" @click="generateShoppingList">
          <template #icon>🛒</template>
          生成采购清单
        </n-button>
      </n-space>
    </div>

    <n-card class="week-view">
      <n-grid cols="7" x-gap="8" y-gap="8">
        <n-grid-item v-for="(day, index) in weekDays" :key="index">
          <div class="day-column">
            <div class="day-header">{{ day }}</div>
            
            <n-space vertical class="meals">
              <div
                v-for="mealType in mealTypes"
                :key="mealType.value"
                class="meal-slot"
                @click="openRecipeSelector(index, mealType.value)"
              >
                <div class="meal-label">{{ mealType.label }}</div>
                <div class="meal-content">
                  <template v-if="getDayMenu(index, mealType.value)">
                    <div class="recipe-name">
                      {{ getDayMenu(index, mealType.value)?.recipe?.name }}
                    </div>
                    <n-tag size="small" type="info">
                      {{ getDayMenu(index, mealType.value)?.recipe?.difficulty }}
                    </n-tag>
                  </template>
                  <template v-else>
                    <span class="empty-text">+ 添加菜谱</span>
                  </template>
                </div>
              </div>
            </n-space>
          </div>
        </n-grid-item>
      </n-grid>
    </n-card>

    <n-modal
      v-model:show="showRecipeSelector"
      preset="dialog"
      title="选择菜谱"
      style="width: 700px;"
    >
      <n-tabs type="line" animated>
        <n-tab-pane name="favorites" tab="⭐ 收藏">
          <recipe-list
            :recipes="favoriteRecipes"
            @select="selectRecipe"
          />
        </n-tab-pane>
        <n-tab-pane name="all" tab="📖 全部">
          <recipe-list
            :recipes="allRecipes"
            @select="selectRecipe"
          />
        </n-tab-pane>
      </n-tabs>
    </n-modal>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { menuApi, recipeApi } from '@/api/requests'
import { useMessage } from 'naive-ui'
import { addWeeks, startOfWeek, format, getWeek, getYear } from 'date-fns'
import { zhCN } from 'date-fns/locale'
import RecipeList from '@/components/RecipeList.vue'

const message = useMessage()

interface DayMenu {
  id?: number
  day_of_week: number
  meal_type: string
  recipe?: any
  recipe_id?: number
}

interface WeeklyMenu {
  id?: number
  year: number
  week: number
  day_menus: DayMenu[]
}

const currentWeek = ref(getWeek(new Date()))
const currentYear = ref(getYear(new Date()))
const weeklyMenu = ref<WeeklyMenu | null>(null)
const showRecipeSelector = ref(false)
const selectedDay = ref(0)
const selectedMealType = ref('')
const allRecipes = ref<any[]>([])
const favoriteRecipes = ref<any[]>([])

const weekDays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']

const mealTypes = [
  { label: '早餐', value: 'breakfast' },
  { label: '午餐', value: 'lunch' },
  { label: '晚餐', value: 'dinner' },
]

const getDayMenu = (dayIndex: number, mealType: string) => {
  if (!weeklyMenu.value?.day_menus) return null
  return weeklyMenu.value.day_menus.find(
    m => m.day_of_week === dayIndex && m.meal_type === mealType
  )
}

const loadWeekMenu = async () => {
  try {
    const data: any = await menuApi.getWeek(currentYear.value, currentWeek.value)
    weeklyMenu.value = data
  } catch (error) {
    message.error('加载菜单失败')
  }
}

const loadRecipes = async () => {
  try {
    const [all, favorites]: any[] = await Promise.all([
      recipeApi.list(),
      recipeApi.favorites(),
    ])
    allRecipes.value = all || []
    favoriteRecipes.value = favorites || []
  } catch (error) {
    console.error('加载菜谱失败', error)
  }
}

const changeWeek = (delta: number) => {
  const currentDate = new Date(currentYear.value, 0, 1 + (currentWeek.value - 1) * 7)
  const newDate = addWeeks(currentDate, delta)
  currentWeek.value = getWeek(newDate)
  currentYear.value = getYear(newDate)
  loadWeekMenu()
}

const goToCurrentWeek = () => {
  currentWeek.value = getWeek(new Date())
  currentYear.value = getYear(new Date())
  loadWeekMenu()
}

const openRecipeSelector = (dayIndex: number, mealType: string) => {
  selectedDay.value = dayIndex
  selectedMealType.value = mealType
  showRecipeSelector.value = true
}

const selectRecipe = async (recipe: any) => {
  try {
    if (!weeklyMenu.value?.id) {
      message.warning('菜单数据加载中，请稍后重试')
      return
    }
    
    await menuApi.updateDayMenu(weeklyMenu.value.id, {
      day_of_week: selectedDay.value,
      meal_type: selectedMealType.value,
      recipe_id: recipe.id
    })
    
    message.success(`已选择：${recipe.name}`)
    showRecipeSelector.value = false
    loadWeekMenu()
  } catch (error) {
    message.error('更新失败')
  }
}

const generateShoppingList = async () => {
  try {
    if (!weeklyMenu.value?.id) {
      message.warning('请先保存菜单')
      return
    }
    await menuApi.generateShoppingList(weeklyMenu.value.id)
    message.success('采购清单已生成')
  } catch (error) {
    message.error('生成失败')
  }
}

onMounted(() => {
  loadWeekMenu()
  loadRecipes()
})
</script>

<style scoped>
.weekly-menu {
  padding: 20px;
}

.header {
  margin-bottom: 20px;
}

.week-title {
  font-size: 18px;
  font-weight: bold;
}

.week-view {
  overflow-x: auto;
}

.day-column {
  min-width: 140px;
}

.day-header {
  text-align: center;
  font-weight: bold;
  padding: 8px 0;
  background: #f5f7f9;
  border-radius: 4px;
  margin-bottom: 8px;
}

.meal-slot {
  border: 1px dashed #ddd;
  border-radius: 8px;
  padding: 8px;
  min-height: 80px;
  cursor: pointer;
  transition: all 0.3s;
}

.meal-slot:hover {
  border-color: #18a058;
  background: #f0f9f4;
}

.meal-label {
  font-size: 12px;
  color: #999;
  margin-bottom: 4px;
}

.meal-content {
  min-height: 40px;
}

.recipe-name {
  font-size: 13px;
  color: #333;
  margin-bottom: 4px;
}

.empty-text {
  font-size: 12px;
  color: #ccc;
}
</style>
