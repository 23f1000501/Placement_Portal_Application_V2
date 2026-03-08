<script setup>

	import { ref, reactive, onMounted } from 'vue'
	import { useRouter } from 'vue-router'
	
	const router = useRouter()
	const token = ref('')
	const companyName = ref(0)
	const hrName = ref(0)
	const hrContact = ref(0)
	const yourJobs = ref([])
	
	
	const error = ref('')

	async function dashboard() {
		
		console.log("TOKEN:", token.value)
		const response = await fetch('http://127.0.0.1:5000/dashboard', {
						
						method: "GET",

						headers: {
							
							
							"Authorization": `Bearer ${token.value}`
							}						
						})

		const data = await response.json()

		if ( response.ok ) {
			companyName.value = data.companyName
			hrName.value = data.hrName
			hrContact.value = data.hrContact
			yourJobs.value = data.yourJobs
			
			}
		else {
			error.value = data.msg
			}

		}


	onMounted(()=>{
		token.value = localStorage.getItem('token')
		if(!token.value) { router.push('/')}
		dashboard()})


</script>


<template>
	<h1>Welcome {{companyName}}</h1>

	<div>

		<div>hrName: {{hrName}}</div>
		
                <div>hrContact: {{hrContact}}</div>
		
		<div v-for="job in yourJobs" :key="job.id">
			{{job.title}}
		</div>
	</div>

</template>


<style scoped>
</style>
