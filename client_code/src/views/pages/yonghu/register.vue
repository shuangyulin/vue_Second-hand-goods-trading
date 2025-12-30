<template>
	<div>
		<div class="register_view">
			<el-form :model="registerForm" class="register_form">
				<div class="title_view">{{projectName}}注册</div>
				<div class="list_item">
					<div class="list_label">用户姓名：</div>
					<input class="list_inp"
					 v-model="registerForm.yonghuxingming" 
					 placeholder="请输入用户姓名"
					 type="text"
					 />
				</div>
				<div class="list_item">
					<div class="list_label">年龄：</div>
					<input class="list_inp"
					 v-model="registerForm.nianling" 
					 placeholder="请输入年龄"
					 type="text"
					 />
				</div>
				<div class="list_item">
					<div class="list_label">账号：</div>
					<input class="list_inp"
					 v-model="registerForm.zhanghao" 
					 placeholder="请输入账号"
					 type="text"
					 />
				</div>
				<div class="list_item">
					<div class="list_label">密码：</div>
					<input class="list_inp"
					 v-model="registerForm.mima" 
					 placeholder="请输入密码"
					 type="password"
					 />
				</div>
				<div class="list_item">
					<div class="list_label">确认密码：</div>
					<input class="list_inp" v-model="registerForm.mima2" type="password" placeholder="请输入确认密码" />
				</div>
				<div class="list_item">
					<div class="list_label">头像：</div>
					<div class="list_file_list">
						<uploads
							action="file/upload" 
							tip="请上传头像"
							style="width: 100%;text-align: left;"
							:fileUrls="registerForm.touxiang?registerForm.touxiang:''" 
							@change="touxiangUploadSuccess">
						</uploads>
					</div>
				</div>
				<div class="list_item">
					<div class="list_label">手机号码：</div>
					<input class="list_inp" v-model="registerForm.mobile" placeholder="手机号" />
				</div>
				<div class="list_code">
					<div class="list_code_label">验证码：</div>
					<div class="list_code_item">
						<input class="list_code_inp" v-model="phoneCode" placeholder="请输入验证码" />
						<el-button class="list_code_btn" :disabled="getCodeType" :type="getCodeType?'info':'primary'" @click="getPhoneCode">{{setCode}}</el-button>
					</div>
				</div>
				<div class="list_btn">
					<el-button class="register" type="success" @click="handleRegister">注册</el-button>
					<div class="r-login" @click="close">已有账号，直接登录</div>
				</div>
			</el-form>	
		</div>
	</div>
</template>
<script setup>
	import {
		ref,
		getCurrentInstance,
		nextTick,
		onMounted,
	} from 'vue';
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const projectName = context?.$project.projectName
	//获取注册类型
	import { useRoute } from 'vue-router';
	const route = useRoute()
	const tableName = ref('yonghu')
	
	//公共方法
	const getUUID=()=> {
		return new Date().getTime();
	}
	
	const registerForm = ref({
	})
	//验证码
	const time = ref(0)
	const setCode = ref('发送验证码')
	const getCodeType = ref(false)
	const timer=()=>{
		if(time.value>0){
			getCodeType.value = true
			setCode.value = time.value + 's'
			time.value--
			setTimeout(()=>{
				timer()
			},1000)
		}else{
			time.value = 0
			setCode.value = '发送验证码'
			getCodeType.value = false
		}
	}
	//手机验证码
	const phoneCode = ref('')
	const getPhoneCode=()=>{
		if((!registerForm.value.mobile)){
			context?.$toolUtil.message(`手机号不能为空`,'error')
			return false
		}
		if(!context?.$toolUtil.isMobile(registerForm.value.mobile)){
			context?.$toolUtil.message(`手机号不正确`,'error')
			return false
		}
		time.value = 60
		timer()
		context?.$http({
			url:`${tableName.value}/sendsms?mobile=`+registerForm.value.mobile,
			method:'get'
		}).then(res=>{
			context?.$toolUtil.message(`发送成功`,'success')
		})
	}
	const init=()=>{
	}
    const touxiangUploadSuccess=(fileUrls)=> {
        registerForm.value.touxiang = fileUrls;
    }
	// 多级联动参数
	//注册按钮
	const handleRegister = () => {
		let url = tableName.value +"/register";
		if((!registerForm.value.yonghuxingming)){
			context?.$toolUtil.message(`用户姓名不能为空`,'error')
			return false
		}
		if((!registerForm.value.nianling)){
			context?.$toolUtil.message(`年龄不能为空`,'error')
			return false
		}
		if((!registerForm.value.zhanghao)){
			context?.$toolUtil.message(`账号不能为空`,'error')
			return false
		}
		if((!registerForm.value.mima)){
			context?.$toolUtil.message(`密码不能为空`,'error')
			return false
		}
		if(registerForm.value.mima!=registerForm.value.mima2){
			context?.$toolUtil.message('两次密码输入不一致','error')
			return false
		}
		if(registerForm.value.touxiang!=null){
			registerForm.value.touxiang = registerForm.value.touxiang.replace(new RegExp(context?.$config.url,"g"),"");
		}
		if(registerForm.value.mobile&&(!context?.$toolUtil.isMobile(registerForm.value.mobile))){
			context?.$toolUtil.message(`手机号应输入手机格式`,'error')
			return false
		}
		if(registerForm.value.money&&(!context?.$toolUtil.isNumber(registerForm.value.money))){
			context?.$toolUtil.message(`余额应输入数字`,'error')
			return false
		}
        url=tableName.value+"/register?smscode="+phoneCode.value;
        if(registerForm.value.mobile&&(!context?.$toolUtil.isMobile(registerForm.value.mobile))){
            context?.$toolUtil.message('请输入正确的手机格式','error')
            return false
        }
		if((!phoneCode.value)){
			context?.$toolUtil.message('验证码不能为空','error')
			return false
		}
		context?.$http({
			url:url,
			method:'post',
			data:registerForm.value
		}).then(res=>{
			context?.$toolUtil.message('注册成功','success', obj=>{
				context?.$router.push({
					path: "/login"
				});
			})
		})
	}
	//返回登录
	const close = () => {
		context?.$router.push({
			path: "/login"
		});
	}
	init()
	onMounted(()=>{

	})
</script>
<style lang="scss" scoped>
	.register_view {
        background-image: url("http://clfile.zggen.cn/20250104/313cb66acd0d45d1b58f42fa6391423b.webp");
		// 表单盒子
		.register_form {
		}
		// 标题样式
		.title_view {
		}
		// item盒子
		.list_item {
			// label
			.list_label {
			}
			// 输入框
			:deep(.list_inp) {

			}
		}
		// 验证码盒子
		.list_code {
			// 验证码label
			.list_code_label {
			}
			// 验证码item
			.list_code_item {
				// 输入框
				:deep(.list_code_inp) {

				}
				// 验证码按钮
				.list_code_btn {
				}
			}
		}
		//图片上传样式
		.list_file_list  {
			//提示语
			:deep(.el-upload__tip){
			}
			//外部盒子
			:deep(.el-upload--picture-card){
				//图标
				.el-icon{
				}
			}
			:deep(.el-upload-list__item) {
			}
		}
		//按钮盒子
		.list_btn {
			//注册按钮
			.register {
			}
			//注册按钮悬浮样式
			.register:hover {
			}
			//已有账号
			.r-login {
			}
		}
	}
</style>
<style>

.register_view {
    min-height: 100vh;
    position: relative;
    display: flex;
    align-items: flex-start;
    
    padding: 10vh 10%;
    background-attachment: fixed;
    background-size: 100% 100%;
}


.register_view .register_form{
    width: 30vw;
    padding: 30px 1vw;
    display: flex;
    flex-wrap: wrap;
    background-position: right;
    color: #000;
    justify-content: center;
    border-radius: 0;
    background: #fff;
    position: relative;
    overflow-y: auto;
    height: 80vh;
    
}


.register_view .outTitle_view{
    display: flex;
    align-items: center;
    padding: 0px 0px 40px;
    margin:0 50% 0 0;
}
.register_view .outTitle_view .outTilte {
	font-size:32px;
	font-weight:600;
	text-align:center;
	background:-webkit-linear-gradient(left,#147B96,#7aa8c9 25%,#147B96 50%,#7aa8c9 75%,#147B96);
	color:transparent;
	-webkit-background-clip:text;
	background-size:200% 100%;
	animation:masked-animation 1s infinite linear;
}


.register_view .register_form .list_item{
    display: flex;
    align-items: center;
    width: 100%;
    margin: 0 0 10px;
    background: #fff;
    padding: 10px;
    
    border-radius: 6px;
    position: relative;
    z-index: 1;
    min-height: 50px;
}

.register_view .register_form .list_item .list_label{
    width: 100px;
    font-size: 16px;
    text-align: center;
    color: var(--theme);
}
.register_view .register_form .list_item .list_inp{
    line-height: 30px;
    border:none;
    border-bottom: 0;
    padding: 0px 10px;
    width: calc(100% - 120px);
    color:#999;
    font-size: 16px;
    border: 1px solid rgba(199, 199, 199, 1);
}
.register_view .register_form .list_item .list_date{
    width: calc(100% - 120px)!important;
    line-height: 30px;
    border: 1px solid rgba(199, 199, 199, 1);
    box-sizing: border-box;
    border-radius: 0px;
    color:#999;
    font-size: 16px;
}
.register_view .register_form .list_item .list_sel{
    line-height: 30px;
    border: 1px solid rgba(199, 199, 199, 1);
    box-sizing: border-box;
    width: calc(100% - 120px);
    padding: 0px 10px;
    border-radius: 0px;
    color:#999;
    font-size: 16px;
}


.register_view .register_form .list_item .list_file_list{
    width: calc(100% - 120px);
}

.register_view .register_form .list_item .el-upload--picture-card{
    background-color: rgb(255, 255, 255);
    width: 90px;
    height: 60px;
    line-height: 60px;
    text-align: center;
    border: 1px solid rgb(221, 221, 221);
    border-radius: 0px;
    cursor: pointer;
}

.register_view .register_form .list_item .el-upload--picture-card .el-icon{
    font-size: 22px;
    color: rgb(153, 153, 153);
}

.register_view .register_form .list_item .el-upload__tip{
    font-size: 16px;
    color: rgb(153, 153, 153);
    margin: 7px 0px 0px;
    display: flex;
    align-items: center;
    justify-content: flex-start;
}


.register_view .register_form .list_item .el-upload-dragger{
    background-color: rgb(255, 255, 255);
    border: 1px solid rgb(221, 221, 221);
    border-radius: 0px;
    box-sizing: border-box;
    width: 100%;
    height: auto;
    text-align: center;
    cursor: pointer;
    overflow: hidden;
    padding: 10px;
}

.register_view .register_form .list_item .el-upload-dragger .el-icon--upload{
    font-size: 60px;
    color: var(--theme);
    line-height: 50px;
    margin: 0px;
}

.register_view .register_form .list_item .el-upload-dragger .el-upload__text{
    font-size: 16px;
    color: rgb(153, 153, 153);
    margin: 5px 0px 0px;
}

.register_view .register_form .list_item .el-upload-dragger .el-upload__text em{
    color: var(--theme);
}


.register_view .register_form .list_item .list_radio{
    display: flex;
    width: calc(100% - 120px);
    align-items: center;
    flex-wrap: wrap;
}

.register_view .register_form .list_item .list_radio .el-radio{
    width: auto;
    margin: 0px 20px 0px 0px;
    display: flex;
    align-items: center;
}

.register_view .register_form .list_item .list_radio .el-radio .el-radio__inner{
    border-color: rgb(153, 153, 153);
    background: rgb(255, 255, 255);
}

.register_view .register_form .list_item .list_radio .el-radio.is-checked .el-radio__inner{
    border-color: var(--theme);
    background: var(--theme);
}

.register_view .register_form .list_item .list_radio .el-radio .el-radio__label{
    color: #999;
    font-size: 16px;
}

.register_view .register_form .list_item .list_radio .el-radio.is-checked .el-radio__label{
    color: var(--theme);
}


.register_view .register_form .list_item .list_checkbox{
    display: flex;
    width: calc(100% - 120px);
    flex-wrap: wrap;
    align-items: center;
}

.register_view .register_form .list_item .list_checkbox .el-checkbox{
    width: auto;
    margin: 0px 15px 0px 0px;
    display: flex;
    justify-content: center;
    align-items: center;
}

.register_view .register_form .list_item .list_checkbox .el-checkbox .el-checkbox__inner{
    border-color: #999;
    background: rgb(255, 255, 255);
}

.register_view .register_form .list_item .list_checkbox .el-checkbox.is-checked .el-checkbox__inner{
    border-color: var(--theme);
    background: var(--theme);
}

.register_view .register_form .list_item .list_checkbox .el-checkbox .el-checkbox__label{
    color: #999;
    font-size: 16px;
}

.register_view .register_form .list_item .list_checkbox .el-checkbox.is-checked .el-checkbox__label{
    color: #999;
}


.register_view .register_form .list_code{
    display: flex;
    align-items: center;
    width: 100%;
    justify-content: center;
    margin: 0;
    padding: 10px;
    background: #fff;
    border-radius: 6px;
    
    position: relative;
    margin-bottom: 20px;
    z-index: 1;
}
.register_view .register_form .list_code .list_code_label{
    width: 120px;
    text-align: right;
    font-size: 16px;
    text-align: center;
    flex-shrink: 0;
    color: var(--theme);
}
.register_view .register_form .list_code .list_code_item{
    display: flex;
    align-items: center;
    border: 1px solid rgba(199, 199, 199, 1);
    flex: 1;
}
.register_view .register_form .list_code .list_code_item .list_code_inp{
    height: 30px;
    line-height: 36px;
    border:none;
    border-bottom: none;
    padding: 0px 10px;
    width: calc(100% - 110px);
    font-size: 16px;
    border-right: 0px;
    flex: 1;
}
.register_view .register_form .list_code .list_code_btn{
    padding:0px;
    width: 120px;
    height: 40px;
    line-height: 36px;
    text-align: center;
    border-radius: 0;
    border: none;
    background: var(--theme);
    color: rgb(255, 255, 255);
    font-size: 14px;
    margin-left:10px;
    border-radius: 0;
}


.register_view .register_form .list_btn{
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    justify-content: center;
    width: 100%;
    margin: 20px 0px 0px;
    padding: 0;
    bottom: 0;
}

.register_view .register_form .list_btn .register{
    margin: 0;
    padding: 0px 10px;
    width: 100%;
    height: 44px;
    font-size: 16px;
    color: rgb(255, 255, 255);
    border: 0px;
    background: var(--theme);
    cursor: pointer;
    min-width:120px;
    border-radius: 0;
}

.register_view .register_form .list_btn .r-login{
    width: 100%;
    cursor: pointer;
    padding: 10px 0px 0px;
    color: rgba(94, 94, 94, 1);
    font-size: 16px;
    text-align: center;
    margin-top: 30px;
}
.register_view .register_form .list_btn .r-login:hover{
    text-decoration:underline;
}


.register_view .title_view {
    
    font-size: 24px;
    margin-bottom: 20px;
}

.register_view i {
    line-height: 30px!important;
}

.register_view .register_form:after {
    position: absolute;
    content: '';
    width: 50vw;
    height: 80vh;
    right: -800px;
    top: 10vh;
    background: url(http://clfile.zggen.cn/20250104/22c65611c1bd4b2da6c2c0fba58ece03.webp);
    background-size: 100% 100%;
    position: fixed;
    left: calc(40vw - 17px);
    z-index: 0;
    pointer-events: none;
}
</style>