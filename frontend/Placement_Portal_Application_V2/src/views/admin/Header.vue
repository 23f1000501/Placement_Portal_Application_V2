<script setup>

	import { useRouter } from 'vue-router'

	const router = useRouter()

	const dashboard = ()=> { router.push('/admin') }
	const students = ()=> { router.push('/admin/students') }
	const companies = ()=> { router.push('/admin/companies') }
	const activeJobs = ()=> { router.push('/admin/active-jobs') }
	const activeApplications = ()=> { router.push('/admin/active-applications') }
	
	const logout = ()=> {
		
		localStorage.removeItem('token')
		router.push('/')

	}




</script>


<template>

	<div>
		<button @click='dashboard'>Dashboard</button>
		<button @click='companies'>Companies</button>
		<button @click='students'>Students</button>
		<button @click='activeJobs'>Active Jobs</button>
		<button @click='activeApplications'>Active Applications</button>
		<button @click='logout'>Logout</button>
	</div>

</template>



<style scoped></style>
