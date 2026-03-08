<script setup>
	import { ref , reactive , computed } from 'vue'
	import { useRouter } from 'vue-router' 

	const role = ref('Select')
	const error = ref('')

	const router = useRouter()
	
	const commonData = reactive({
	'email': '',
	'password': ''
	})

	const studentData = reactive({
	'roll': '',
	'name': '',
	'branch': '',
        'year': '',
        'contact': '',
	'resumeLink': ''
	})

	const companyData = reactive({
        'companyName': '',
        'description': '',
        'location': '',
        'website': '',
        'hrName': '',
        'hrContact': ''
        })

	const confirmPassword = ref('')
	const passwordMismatch = computed(()=>{return commonData.password !== confirmPassword.value})

	const studentUrl = "http://127.0.0.1:5000/student/register"
	const companyUrl = "http://127.0.0.1:5000/company/register"

	async function submit_student() {
		
		error.value = ""

		const payload = {
			...commonData,
			...studentData
			}
		
		try {

			const response = await fetch(studentUrl, {
				method: 'POST',
				headers: {
					"Content-Type": "application/json"
				},
				body: JSON.stringify(payload)
				})


			
			const data = await response.json()
			
			if (!response.ok) {
				error.value = data.message || 'Registring Failure'
				return
			}
			
			localStorage.setItem('message', data.message)

			router.push('/')
		} catch (err) {
			error.value = err
		}


		}
	
	

	async function submit_company() {

                error.value = ""

                const payload = {
                        ...commonData,
                        ...companyData
                        }

                try {

                        const response = await fetch(companyUrl, {
                                method: 'POST',
                                headers: {
                                        "Content-Type": "application/json"
                                },
                                body: JSON.stringify(payload)
                                })



                        const data = await response.json()

                        if (!response.ok) {
                                error.value = data.message || 'Registring Failure'
                                return
                        }


			localStorage.setItem('message', data.message)

                        router.push('/')
                } catch (err) {
                        error.value = err
                }


                }

</script>


<template>
	
	<select v-model='role' >
		<option disabled value='Select' selected>Select role</option>
		<option value='student' >Student</option>
		<option value='company' >Company</option>
	</select>


	<div v-if="role == 'student'">
		<div>Student Registration</div>

		<div>
			<form @submit.prevent="submit_student">
				<input v-model="commonData.email" type='email' required placeholder="Email">
				 <input v-model="studentData.name" type='text' required placeholder="Name">
				  <input v-model="studentData.roll" type='text' required placeholder="Roll number">
				   <input v-model="studentData.branch" type='text' required placeholder="Branch">
				    <input v-model="studentData.year" type='text' required placeholder="Year">
				     <input v-model="studentData.contact" type='text' required placeholder="Contact">
				      <input v-model="studentData.resumeLink" type='text' required placeholder="Resume Drive Link">
				       <input v-model="commonData.password" type='password' required placeholder="Password">
					<input type='password' required placeholder="Confirm Password" v-model="confirmPassword">
					 <input type='submit' value='Submit' :disabled="passwordMismatch">
			</form>
		</div>

		<div v-if='error'>Error: {{error}}</div>
	</div>

	<div v-else-if="role == 'company'">
			<div>Student Registration</div>

                <div>
                        <form @submit.prevent="submit_company">
                                <input v-model="commonData.email" type='email' required placeholder="Email">
                                 <input v-model="companyData.companyName" type='text' required placeholder="Company Name">
				 <input v-model="companyData.description" type='text' required placeholder="Company Description">
				 <input v-model="companyData.location" type='text' required placeholder="Location">
				 <input v-model="companyData.website" type='text' required placeholder="Website">
				 <input v-model="companyData.hrName" type='text' required placeholder="HR Name">
				 <input v-model="companyData.hrContact" type='text' required placeholder="HR Contact">
				 <input v-model="commonData.password" type='password' required placeholder="Password">
				 <input v-model="confirmPassword" type='password' required placeholder="Confirm Password">
                                 <input type='submit' value='Submit' :disabled="passwordMismatch">
                        </form>
                </div>
		<div v-if='error'>Error: {{error}}</div>
	</div>

</template>

<style scoped>
</style>
