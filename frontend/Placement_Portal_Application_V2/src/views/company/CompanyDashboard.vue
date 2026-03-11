<script setup>

	import { ref, onMounted } from 'vue'
	import { useRouter } from 'vue-router'

	const router = useRouter()
	const token = ref('')


        const Jobs = ref([])
        const Applications = ref([])
        const Shortlisted = ref([])
	const Selected = ref([])

	const showJobDetail = ref(false)


	const formJobTitle = ref('')
	const formDescription = ref('')
	const formEligibility = ref('')
	const formDeadline = ref('')

	const formInterviewSchedule = ref({})
	const formFeedback = ref({})


	async function getDashboard() {

                token.value = localStorage.getItem('token')

                if (!token.value){
                        router.push('/')
                }


                const response = await fetch(`http://127.0.0.1:5000/company`, {

                        method: 'GET',
                        headers: {
                                'Authorization': `Bearer ${token.value}`
                        }

                        })

                const data = await response.json()

                if (response.ok) {
                        Jobs.value = data.Jobs
                        Applications.value = data.Applications
                        Shortlisted.value = data.Shortlisted
                        console.log('data is \n', data)
			showJobDetail.value = false

                } else {

                        alert(data.msg)
                }

        }



	const updateJobStatus = async (jobId)=> {
		
		try {

			const response = await fetch(`http://127.0.0.1:5000/company/update-status`, {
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
				Jobs.value = data.Jobs
				showJobDetail.value = true
			} else {
				alert(`error: ${data.msg}`)
			}
		} catch (err) {
			alert(err)
		}

        }




	const rejectApplication = async (applicationId)=> {
		
		if (!formFeedback.value[applicationId]){
			alert("You need to provide feedback!")
			return
		}
			


                const response = await fetch(`http://127.0.0.1:5000/company/reject-application`, {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'application_id': applicationId,
                                'feedback': formFeedback.value[applicationId]
                        })
                })

                const data = await response.json()

                if (response.ok) {
			Applications.value = data.Applications
                        Shortlisted.value = data.Shortlisted
                        Selected.value = data.Selected
                        showJobDetail.value = true
                } else {
                        alert(`error: ${data.msg}`)
                }

        }


	

	const selectApplication = async (applicationId)=> {

                const response = await fetch(`http://127.0.0.1:5000/company/select-application`, {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'application_id': applicationId
                        })
                })

                const data = await response.json()

                if (response.ok) {
                        Applications.value = data.Applications
                        Shortlisted.value = data.Shortlisted
                        Selected.value = data.Selected
                        showJobDetail.value = true
                } else {
                        alert(`error: ${data.msg}`)
                }

        }




	const shortlistApplication = async (applicationId)=> {

		if (!formFeedback.value[applicationId]){
                        alert("You need to provide feedback!")
                        return
                }

		if (!formInterviewSchedule.value[applicationId]){
                        alert("You need to provide Interview Schedule!")
                        return
                }

                const response = await fetch(`http://127.0.0.1:5000/company/shortlist-application`, {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'application_id': applicationId,
				'interview_schedule': formInterviewSchedule.value[applicationId],
				'feedback': formFeedback.value[applicationId]
                        })
                })

                const data = await response.json()

                if (response.ok) {
                        Applications.value = data.Applications
                        Shortlisted.value = data.Shortlisted
                        Selected.value = data.Selected
                        showJobDetail.value = true
                } else {
                        alert(`error: ${data.msg}`)
                }

        }





	const createJob = async ()=> {
		
		try {

			const response = await fetch(`http://127.0.0.1:5000/company/create-job`, {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json',
					'Authorization': `Bearer ${token.value}`
				},
				body: JSON.stringify({
					'title': formJobTitle.value,
					'description': formDescription.value,
					'eligibility': formEligibility.value,
					'deadline': formDeadline.value
				})
			})

			const data = await response.json()

			if (response.ok) {
				Jobs.value = data.Jobs
				showJobDetail.value = false
			} else {
				alert(`error: ${data.msg}`)
			}
		} catch(err) {
			alert(err)
		}

        }


	const showJobDetails = async (jobId)=> {

                try {
			
			

			const response = await fetch(`http://127.0.0.1:5000/company/job-detail/${jobId}`, {
                                method: 'GET',
                                headers: {
                                        'Content-Type': 'application/json',
                                        'Authorization': `Bearer ${token.value}`
                                }
                                })
                        

                        const data = await response.json()

                        if (response.ok) {
                                Applications.value = data.Applications
				Shortlisted.value = data.Shortlisted
				Selected.value = data.Selected
				showJobDetail.value = true
                        } else {
                                alert(`error: ${data.msg}`)
                        }
                } catch (err) {
                        alert(err)
                }

        }

	onMounted(getDashboard)
</script>


<template>

	<form @submit.prevent='createJob'>
		<input type='text' required v-model='formJobTitle' placeholder='Job Title'>
		<input type='text' required v-model='formDescription' placeholder='Description'>
		<input type='text' required v-model='formEligibility' placeholder='Eligibility'>
		<input type='datetime-local' required v-model='formDeadline' placeholder='Deadline'>
		<input type='submit' placeholder='Submit'>
	</form>

	
        <div v-if='!showJobDetail'>
		<h2> Your Jobs </h2>
                <table>
                        <tr>
				<th>Title</th>
                                <th>Description</th>
                                <th>Eligibility</th>
                                <th>Deadline</th>
                                <th>Approval Status</th>
                                <th>Job Status</th>
                                <th>Created On</th>
				<th>Applicant Count</th>
                                <th>Action</th>
                        </tr>

                        <tr v-for='job in Jobs' :key="job.id">
				<td>{{job.title}}</td>
                                <td>{{job.description}}</td>
                                <td>{{job.eligibility}}</td>
                                <td>{{job.deadline}}</td>
                                <td>{{job.approvalStatus}}</td>
                                <td>{{job.status}}</td>
                                <td>{{job.createdAt}}</td>
				<td>{{job.applicantCount}}</td>

				<td>
					<button @click='showJobDetails(job.id)'>View Details</button>
					<button @click='updateJobStatus(job.id)'>Change Job Status</button>
				</td>

                        </tr>
                </table>

        </div>


	<div v-if='showJobDetail'>

		<div>

			<h2>Pending Applicants</h2>
			<table>
				<tr>
					<th>Name</th>
					<th>Roll Number</th>
					<th>Branch</th>
					<th>Year</th>
					<th>Resume</th>
					<th>Application Status</th>
					<th>Schedule Interview</th>
					<th>Your Feedback</th>
					<th>Action</th>
				</tr>

				<tr v-for='application in Applications' :key='application.id'>
					<td>{{application.studentName}}</td>
					<td>{{application.studentRoll}}</td>
					<td>{{application.studentBranch}}</td>
					<td>{{application.studentYear}}</td>
					<td><a :href="application.resumeLink" target='_blank'>Resume</a></td>
					<td>{{application.status}}</td>
					<td>
							<input type='datetime-local' v-model='formInterviewSchedule[application.id]'>
							<input type='text' required v-model='formFeedback[application.id]'>
							<button @submit="shortlistApplication(application.id)">Shortlist Candidate</button>
						
					</td>

					<td>
						<button @click='rejectApplication(application.id)'>Reject Student</button>
					</td>

				</tr>
			</table>

		</div>






		<div>

                        <h2>Shortlisted Applicants</h2>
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
                                        <th>Action</th>
                                </tr>

                                <tr v-for='application in Shortlisted' :key='application.id'>
                                        <td>{{application.studentName}}</td>
                                        <td>{{application.studentRoll}}</td>
                                        <td>{{application.studentBranch}}</td>
                                        <td>{{application.studentYear}}</td>
                                        <td><a :href="application.resumeLink" target='_blank'>Resume</a></td>
                                        <td>{{application.status}}</td>
					<td>{{application.interviewSchedule}}</td>
					<td>{{application.feedback}}</td>
					<td>
                                                <button @click='selectApplication(application.id)'>Select Student</button>
                                        </td>

                                </tr>
                        </table>

                </div>




		<div>

                        <h2>Selected Applicants</h2>
                        <table>
                                <tr>
                                        <th>Name</th>
                                        <th>Roll Number</th>
                                        <th>Branch</th>
                                        <th>Year</th>
                                        <th>Resume</th>
                                        <th>Application Status</th>
                                </tr>

                                <tr v-for='application in Selected' :key='application.id'>
                                        <td>{{application.studentName}}</td>
                                        <td>{{application.studentRoll}}</td>
                                        <td>{{application.studentBranch}}</td>
                                        <td>{{application.studentYear}}</td>
                                        <td><a :href="application.resumeLink" target='_blank'>Resume</a></td>
                                        <td>{{application.status}}</td>

                                </tr>
                        </table>

                </div>

	</div>


</template>



<style scoped>





</style>
