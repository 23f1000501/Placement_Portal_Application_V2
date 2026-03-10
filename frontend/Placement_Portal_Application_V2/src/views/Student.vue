<script setup>

	import { ref, reactive, onMounted } from 'vue'
	import { useRouter } from 'vue-router'
	
	const router = useRouter()
	const token = ref('')
	const name = ref('')
	const email = ref('')
	const roll = ref('')
	const resumeLink = ref('')
	const jobPositions = ref([])
	const yourApplications = ref([])
	
	const error = ref(null)

	async function dashboard() {
		
		console.log("TOKEN:", token.value)
		const response = await fetch('http://127.0.0.1:5000/dashboard', {
						
						method: "GET",

						headers: {
							
							
							"Authorization": `Bearer ${token.value}`
							}						
						})

		const data = await response.json()

		console.log('ok till here')
		console.log(response.ok)

		if ( response.ok ) {

			console.log('This below is the data\n')
			console.log(data)
			name.value = data.name
			console.log(`name: ${name}`)
			email.value = data.email
			roll.value = data.roll
			resumeLink.value = data.resumeLink
			jobPositions.value = data.jobPositions
			yourApplications.value = data.yourApplications

			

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
	<h1>Welcome {{name}}</h1>

	<div>email: {{email}}</div>

	<div v-if="error">{{error}}</div>
	

</template>


<style scoped>
</style>
