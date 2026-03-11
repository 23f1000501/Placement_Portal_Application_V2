<script setup>

	import { useRouter } from 'vue-router'

	const router = useRouter()

	const dashboard = ()=> { 
		router.push('/student')
		window.location.reload()
		}
	const logout = ()=> {
		
		localStorage.removeItem('token')
		router.push('/')

	}




</script>


<template>

	<div>
		<button @click='dashboard'>Dashboard</button>
		<button @click='logout'>Logout</button>
	</div>

</template>



<style scoped></style>
