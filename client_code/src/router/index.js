import { createRouter, createWebHashHistory } from 'vue-router'
import index from '../views'
import home from '../views/pages/home.vue'
import login from '../views/pages/login.vue'
import yonghuList from '@/views/pages/yonghu/list'
import yonghuDetail from '@/views/pages/yonghu/formModel'
import yonghuAdd from '@/views/pages/yonghu/formAdd'
import yonghuRegister from '@/views/pages/yonghu/register'
import yonghuCenter from '@/views/pages/yonghu/center'
import yonghushangpinList from '@/views/pages/yonghushangpin/list'
import yonghushangpinDetail from '@/views/pages/yonghushangpin/formModel'
import yonghushangpinAdd from '@/views/pages/yonghushangpin/formAdd'
import newsList from '@/views/pages/news/list'
import ershoushangpinList from '@/views/pages/ershoushangpin/list'
import ershoushangpinDetail from '@/views/pages/ershoushangpin/formModel'
import ershoushangpinAdd from '@/views/pages/ershoushangpin/formAdd'
import storeupList from '@/views/pages/storeup/list'
import shangpinleixingList from '@/views/pages/shangpinleixing/list'
import shangpinleixingDetail from '@/views/pages/shangpinleixing/formModel'
import shangpinleixingAdd from '@/views/pages/shangpinleixing/formAdd'
import cartList from '@/views/pages/shop_order/cart'
import addressList from '@/views/pages/shop_address/list'
import forumList from '@/views/pages/forum/list'
import systemNoticeList from '@/views/pages/systemNotice/list'
import systemNoticeDetail from '@/views/pages/systemNotice/formModel'
import systemNoticeAdd from '@/views/pages/systemNotice/formAdd'
import smsregistercodeList from '@/views/pages/smsregistercode/list'
import smsregistercodeDetail from '@/views/pages/smsregistercode/formModel'
import smsregistercodeAdd from '@/views/pages/smsregistercode/formAdd'
import order_confirm from '@/views/pages/shop_order/confirm'
import ordersList from '@/views/pages/shop_order/list'

const routes = [{
		path: '/',
		redirect: '/index/home'
	},
	{
		path: '/index',
		component: index,
		children: [{
			path: 'home',
			component: home
		}
		, {
			path: 'yonghuList',
			component: yonghuList
		}, {
			path: 'yonghuDetail',
			component: yonghuDetail
		}, {
			path: 'yonghuAdd',
			component: yonghuAdd
		}
		, {
			path: 'yonghuCenter',
			component: yonghuCenter
		}
		, {
			path: 'yonghushangpinList',
			component: yonghushangpinList
		}, {
			path: 'yonghushangpinDetail',
			component: yonghushangpinDetail
		}, {
			path: 'yonghushangpinAdd',
			component: yonghushangpinAdd
		}
		, {
			path: 'newsList',
			component: newsList
		}
		, {
			path: 'ershoushangpinList',
			component: ershoushangpinList
		}, {
			path: 'ershoushangpinDetail',
			component: ershoushangpinDetail
		}, {
			path: 'ershoushangpinAdd',
			component: ershoushangpinAdd
		}
        , {
            path: 'storeupList',
            component: storeupList
        }
		, {
			path: 'shangpinleixingList',
			component: shangpinleixingList
		}, {
			path: 'shangpinleixingDetail',
			component: shangpinleixingDetail
		}, {
			path: 'shangpinleixingAdd',
			component: shangpinleixingAdd
		}
		, {
			path: 'cartList',
			component: cartList
		}
		, {
			path: 'addressList',
			component: addressList
		}
		, {
			path: 'forumList',
			component: forumList
		}
		, {
			path: 'systemNoticeList',
			component: systemNoticeList
		}, {
			path: 'systemNoticeDetail',
			component: systemNoticeDetail
		}, {
			path: 'systemNoticeAdd',
			component: systemNoticeAdd
		}
		, {
			path: 'smsregistercodeList',
			component: smsregistercodeList
		}, {
			path: 'smsregistercodeDetail',
			component: smsregistercodeDetail
		}, {
			path: 'smsregistercodeAdd',
			component: smsregistercodeAdd
		}
		, {
			path: 'order_confirm',
			component: order_confirm
		}
		, {
			path: 'ordersList',
			component: ordersList
		}
		]
	},
	{
		path: '/login',
		component: login
	}
	,{
		path: '/yonghuRegister',
		component: yonghuRegister
	}
]

const router = createRouter({
  history: createWebHashHistory(process.env.BASE_URL),
  routes
})

export default router
