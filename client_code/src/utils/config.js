const config = {
    get() {
        return {
            url : process.env.VUE_APP_BASE_API_URL + process.env.VUE_APP_BASE_API + '/',
            name: process.env.VUE_APP_BASE_API,
			menuList:[
				{
					name: '论坛交流',
					icon: '',
					child:[

						{
							name:'论坛交流',
							url:'/index/forumList'
						},
					]
				},
				{
					name: '用户闲置管理',
					icon: '',
					child:[

						{
							name:'用户商品',
							url:'/index/yonghushangpinList'
						},
					]
				},
				{
					name: '校园资讯管理',
					icon: '',
					child:[

						{
							name:'校园资讯',
							url:'/index/newsList'
						},
					]
				},
				{
					name: '闲置物品管理',
					icon: '',
					child:[

						{
							name:'二手商品',
							url:'/index/ershoushangpinList'
						},
					]
				},
			]
        }
    },
    getProjectName(){
        return {
            projectName: "基于Django的校园二手物品交易系统设计与实现"
        } 
    }
}
export default config
