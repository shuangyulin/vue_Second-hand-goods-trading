	import {
		createRouter,
		createWebHashHistory
	} from 'vue-router'
	import forum from '@/views/forum/list'
	import news from '@/views/news/list'
	import yonghushangpin from '@/views/yonghushangpin/list'
	import address from '@/views/address/list'
	import yonghu from '@/views/yonghu/list'
	import systemNotice from '@/views/systemNotice/list'
	import orders from '@/views/orders/list'
	import ershoushangpin from '@/views/ershoushangpin/list'
	import storeup from '@/views/storeup/list'
	import config from '@/views/config/list'
	import shangpinleixing from '@/views/shangpinleixing/list'
	import users from '@/views/users/list'
	import usersCenter from '@/views/users/center'

export const routes = [{
		path: '/login',
		name: 'login',
		component: () => import('../views/login.vue')
	},{
		path: '/',
		name: '首页',
		component: () => import('../views/index'),
		children: [{
			path: '/',
			name: '首页',
			component: () => import('../views/HomeView.vue'),
			meta: {
				affix: true
			}
		}, {
			path: '/updatepassword',
			name: '修改密码',
			component: () => import('../views/updatepassword.vue')
		}
		
		,{
			path: '/usersCenter',
			name: '管理员个人中心',
			component: usersCenter
		}
		,{
			path: '/forum',
			name: '我的发布',
			component: forum
		}
		,{
			path: '/news',
			name: '校园资讯',
			component: news
		}
		,{
			path: '/yonghushangpin',
			name: '用户商品',
			component: yonghushangpin
		}
		,{
			path: '/address',
			name: '地址',
			component: address
		}
		,{
			path: '/yonghu',
			name: '用户',
			component: yonghu
		}
		,{
			path: '/systemNotice',
			name: '系统公告',
			component: systemNotice
		}
		,{
			path: '/orders',
			name: '订单管理',
			component: orders
		}
		,{
			path: '/ershoushangpin',
			name: '二手商品',
			component: ershoushangpin
		}
		,{
			path: '/storeup',
			name: '我的收藏',
			component: storeup
		}
		,{
			path: '/config',
			name: '轮播图',
			component: config
		}
		,{
			path: '/shangpinleixing',
			name: '商品类型',
			component: shangpinleixing
		}
		,{
			path: '/users',
			name: '管理员',
			component: users
		}
		]
	},
]

const router = createRouter({
	history: createWebHashHistory(process.env.BASE_URL),
	routes
})

export default router
