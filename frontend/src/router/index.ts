import { createRouter, createWebHistory } from 'vue-router'
import Layout from '@/components/Layout.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      component: Layout,
      children: [
        {
          path: '',
          name: 'Dashboard',
          component: () => import('@/views/Dashboard.vue'),
          meta: { title: '仪表盘', icon: '📊' }
        },
        {
          path: 'recipes',
          name: 'Recipes',
          component: () => import('@/views/Recipes.vue'),
          meta: { title: '菜谱库', icon: '📖' }
        },
        {
          path: 'recipes/:id',
          name: 'RecipeDetail',
          component: () => import('@/views/RecipeDetail.vue'),
          meta: { title: '菜谱详情', hideInMenu: true }
        },
        {
          path: 'weekly-menu',
          name: 'WeeklyMenu',
          component: () => import('@/views/WeeklyMenu.vue'),
          meta: { title: '每周菜单', icon: '📅' }
        },
        {
          path: 'shopping',
          name: 'Shopping',
          component: () => import('@/views/ShoppingList.vue'),
          meta: { title: '采购清单', icon: '🛒' }
        },
        {
          path: 'inventory',
          name: 'Inventory',
          component: () => import('@/views/Inventory.vue'),
          meta: { title: '库存管理', icon: '🏪' }
        },
        {
          path: 'analytics',
          name: 'Analytics',
          component: () => import('@/views/Analytics.vue'),
          meta: { title: '数据分析', icon: '📈' }
        },
      ]
    },
  ],
})

router.beforeEach((to, from, next) => {
  document.title = `${to.meta.title || '应用'} - 生鲜菜谱与采购清单`
  next()
})

export default router
