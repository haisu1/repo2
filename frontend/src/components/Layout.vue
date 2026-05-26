<template>
  <n-layout has-sider class="app-layout">
    <n-layout-sider
      bordered
      collapse-mode="width"
      :collapsed-width="64"
      :width="200"
      show-trigger
      @collapse="collapsed = true"
      @expand="collapsed = false"
      class="sidebar"
    >
      <div class="logo">
        <span class="logo-icon">🥗</span>
        <span v-show="!collapsed" class="logo-text">生鲜菜谱</span>
      </div>
      
      <n-menu
        :collapsed="collapsed"
        :collapsed-width="64"
        :collapsed-icon-size="22"
        :options="menuOptions"
        :value="currentRoute"
        @update:value="handleMenuClick"
      />
    </n-layout-sider>

    <n-layout class="main-content">
      <n-layout-header bordered class="header">
        <n-space justify="space-between" align="center">
          <n-breadcrumb>
            <n-breadcrumb-item>首页</n-breadcrumb-item>
            <n-breadcrumb-item v-if="currentTitle">{{ currentTitle }}</n-breadcrumb-item>
          </n-breadcrumb>
          
          <n-space>
            <n-badge :value="notifications" :max="99">
              <n-button quaternary>🔔</n-button>
            </n-badge>
            <n-dropdown :options="userMenuOptions">
              <n-button quaternary>👤 用户</n-button>
            </n-dropdown>
          </n-space>
        </n-space>
      </n-layout-header>

      <n-layout-content class="content">
        <router-view />
      </n-layout-content>
    </n-layout>
  </n-layout>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import type { MenuOption } from 'naive-ui'

const router = useRouter()
const route = useRoute()

const collapsed = ref(false)
const notifications = ref(3)

const menuOptions = computed(() => [
  {
    label: '仪表盘',
    key: 'Dashboard',
    icon: () => '📊',
  },
  {
    label: '菜谱库',
    key: 'Recipes',
    icon: () => '📖',
  },
  {
    label: '每周菜单',
    key: 'WeeklyMenu',
    icon: () => '📅',
  },
  {
    label: '采购清单',
    key: 'Shopping',
    icon: () => '🛒',
  },
  {
    label: '库存管理',
    key: 'Inventory',
    icon: () => '🏪',
  },
  {
    label: '数据分析',
    key: 'Analytics',
    icon: () => '📈',
  },
])

const currentRoute = computed(() => route.name as string)
const currentTitle = computed(() => route.meta.title as string)

const userMenuOptions = [
  { label: '个人设置', key: 'profile' },
  { label: '退出登录', key: 'logout' },
]

const handleMenuClick = (key: string) => {
  router.push({ name: key })
}
</script>

<style scoped>
.app-layout {
  min-height: 100vh;
}

.sidebar {
  background: #fff;
}

.logo {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px 0;
  border-bottom: 1px solid #eee;
  margin-bottom: 10px;
}

.logo-icon {
  font-size: 28px;
}

.logo-text {
  font-size: 18px;
  font-weight: bold;
  margin-left: 8px;
  color: #18a058;
}

.header {
  height: 60px;
  padding: 0 20px;
  display: flex;
  align-items: center;
  background: #fff;
}

.content {
  padding: 20px;
  background: #f5f7f9;
}
</style>
