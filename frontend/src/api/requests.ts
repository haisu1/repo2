import api from '.'

export interface Recipe {
  id: number
  name: string
  description: string
  category: string
  difficulty: string
  prep_time: number
  cook_time: number
  servings: number
  calories?: number
  protein?: number
  fat?: number
  carbohydrates?: number
  is_favorite: boolean
  recipe_ingredients?: any[]
  steps?: any[]
}

export const recipeApi = {
  list: (params?: any) => api.get('/recipes/', { params }),
  get: (id: number) => api.get(`/recipes/${id}/`),
  create: (data: any) => api.post('/recipes/', data),
  update: (id: number, data: any) => api.put(`/recipes/${id}/`, data),
  delete: (id: number) => api.delete(`/recipes/${id}/`),
  favorites: () => api.get('/recipes/favorites/'),
  toggleFavorite: (id: number) => api.post(`/recipes/${id}/toggle_favorite/`),
  random: () => api.get('/recipes/random/'),
}

export const ingredientApi = {
  list: (params?: any) => api.get('/ingredients/', { params }),
  byCategory: (params?: any) => api.get('/ingredients/by-category/', { params }),
}

export const inventoryApi = {
  list: (params?: any) => api.get('/inventory/', { params }),
  create: (data: any) => api.post('/inventory/', data),
  summary: () => api.get('/inventory/summary/'),
  expiring: (days?: number) => api.get('/inventory/expiring/', { params: { days } }),
}

export const menuApi = {
  current: () => api.get('/menu/weekly/current/'),
  getWeek: (year: number, week: number) => api.get(`/menu/weekly/${year}/${week}/`),
  updateDayMenu: (id: number, data: any) => api.post(`/menu/weekly/${id}/update_day_menu/`, data),
  generateShoppingList: (id: number) => api.post(`/menu/weekly/${id}/generate_shopping_list/`),
}

export const shoppingApi = {
  list: () => api.get('/shopping/lists/'),
  active: () => api.get('/shopping/lists/active/'),
  complete: (id: number) => api.post(`/shopping/lists/${id}/complete/`),
  toggleItem: (listId: number, itemId: number) => 
    api.post(`/shopping/lists/${listId}/toggle_item/`, { item_id: itemId }),
  stats: () => api.get('/shopping/lists/stats/'),
}

export const analyticsApi = {
  dashboard: () => api.get('/analytics/dashboard/'),
  wasteStats: () => api.get('/analytics/waste-logs/stats/'),
  wasteTrends: () => api.get('/analytics/waste-logs/trends/'),
  budgetOverview: () => api.get('/analytics/budget-overview/'),
}
