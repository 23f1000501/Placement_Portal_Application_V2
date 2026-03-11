<script setup>

	import { ref, onMounted } from 'vue'
	import { useRouter } from 'vue-router'

	const router = useRouter()
	const token = ref('')


        const Jobs = ref([])
        const Applications = ref([])

	const showApplicationDetail = ref(false)

	const formCompanyName = ref('')
	const formJobTitle = ref('')
	const formDescription = ref('')
	const formEligibility = ref('')

	



	async function getDashboard() {

                token.value = localStorage.getItem('token')

                if (!token.value){
                        router.push('/')
                }


                const response = await fetch(`http://127.0.0.1:5000/student`, {

                        method: 'GET',
                        headers: {
                                'Authorization': `Bearer ${token.value}`
                        }

                        })

                const data = await response.json()

                if (response.ok) {
                        Jobs.value = data.Jobs
			showApplicationDetail.value = false

                } else {

                        alert(data.msg)
                }

        }



	const searchJob = async ()=> {
		
		try {

			const response = await fetch(`http://127.0.0.1:5000/student/search`, {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json',
					'Authorization': `Bearer ${token.value}`
				},
				body: JSON.stringify({
					'company_name': formCompanyName.value,
					'title': formJobTitle.value,
					'description': formDescription.value,
					'eligibility': formEligibility.value
				})
			})

			const data = await response.json()

			if (response.ok) {
				Jobs.value = data.Jobs
				showApplicationDetail.value = false
				console.log(data)
			} else {
				alert(`error: ${data.msg}`)
			}
		} catch (err) {
			alert(err)
		}

        }




	const  applyJob = async (jobId)=> {
		
		try {
			const response = await fetch(`http://127.0.0.1:5000/student/apply`, {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json',
					'Authorization': `Bearer ${token.value}`
				},
				body: JSON.stringify({
					'job_id': jobId,
				})
			})

			const data = await response.json()

			if (response.ok) {
				Applications.value = [data.yourApplication]
				showApplicationDetail.value = true
				console.log(data)
				console.log('Applications.value')
				console.log(Applications.value)
			} else {
				alert(`error: ${data.msg}`)
			}
		} catch(err) {
			alert(err)
		}

        }


	



	onMounted(getDashboard)
</script>


<template>

	<div>

		<form @submit.prevent='searchJob'>
			<input type='text'  v-model='formCompanyName' placeholder='Company Name'>
			<input type='text'  v-model='formJobTitle' placeholder='Job Title'>
			<input type='text'  v-model='formDescription' placeholder='Description'>
			<input type='text'  v-model='formEligibility' placeholder='Eligibility'>
			<input type='submit' placeholder='Submit'>
		</form>

		<div v-if='!showApplicationDetail'>
			<h2> Availiable Jobs </h2>
			<table>
				<tr>
					<th>Company Name</th>
					<th>Title</th>
					<th>Description</th>
					<th>Eligibility</th>
					<th>Deadline</th>
					<th>Job Status</th>
					<th>Posted On</th>
					<th>Action</th>
				</tr>

				<tr v-for='job in Jobs' :key="job.id">
					<td>{{job.companyName}}</td>
					<td>{{job.title}}</td>
					<td>{{job.description}}</td>
					<td>{{job.eligibility}}</td>
					<td>{{job.deadline}}</td>
					<td>{{job.status}}</td>
					<td>{{job.createdAt}}</td>

					<td>
						<button @click='applyJob(job.id)'>Apply</button>
						<button @click='applyJob(job.id)'>Your Application</button>
					</td>

				</tr>
			</table>

		</div>


		<div v-if='showApplicationDetail'>

			<div>

				<h2>Your Application</h2>
				<table>
					<tr>
						<th>Name</th>
						<th>Roll Number</th>
						<th>Branch</th>
						<th>Year</th>
						<th>Resume</th>
						<th>Application Status</th>
						<th>Interview Schedule</th>
						<th>Recruiter Feedback</th>
					</tr>

					<tr v-for='application in Applications' :key='application.id'>
						<td>{{application.studentName}}</td>
						<td>{{application.studentRoll}}</td>
						<td>{{application.studentBranch}}</td>
						<td>{{application.studentYear}}</td>
						<td><a :href="application.resumeLink" target='_blank'>Resume</a></td>
						<td>{{application.status}}</td>
						<td>{{application.interview_schedule}}</td>

						<td>{{application.feedback}}</td>

					</tr>
				</table>

			</div>

		</div>

	</div>


</template>



<style scoped>





</style>
