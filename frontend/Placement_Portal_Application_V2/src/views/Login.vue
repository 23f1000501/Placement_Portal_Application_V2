<script setup>

	import {ref, onMounted } from 'vue'
	import { useRouter } from 'vue-router'
	import { jwtDecode } from 'jwt-decode'

	const router = useRouter()

	const email = ref('')
	const password = ref('')
	
	const error = ref(null)
	const message = ref('')

	async function login() 
	{
		
		try {
			const response = await fetch("http://127.0.0.1:5000/login", {

						method: "POST",
						headers: {

							"Content-Type": "application/json",
						},

						body: JSON.stringify({
						"email": email.value.trim(),
						"password": password.value,
						})
					})
			
			

			const data = await response.json()

			if ( response.code == 400 ) {
				alert(data.msg)
				return
			}
			localStorage.setItem("token", data.token)

			const role = jwtDecode(data.token).role
			
			router.push(`/${role}`)
			console.log(`token: ${data.token}`)


		} catch(err) {
			alert(err)
		}
	}


	const routeRegister = ()=> router.push('/register')

	onMounted(()=> {message.value = localStorage.getItem('message')
                        localStorage.removeItem('message')})				


</script>

<template>
	<div v-if='message'>{{message}}</div>
	<div><button @click.prevent='routeRegister'>Register</button></div>
	<div>
		<form @submit.prevent='login'>
			<input v-model="email" required placeholder="email" type='email'>
			<input v-model="password" type="password" required placeholder="password">
			<button type='submit' >Submit</button>
		</form>

		<h4 v-if="error">Error: {{error}}</h4>
	</div>
</template>


<style scoped>
</style>
