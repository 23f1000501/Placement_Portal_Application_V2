<script setup>

	import { ref, onMounted } from 'vue'
	import { useRouter } from 'vue-router'

	const router = useRouter()
	const token = ref('')

	const showPending = ref(true)
        const showApproved = ref(false)
        const showAll = ref(false)

        const Jobs = ref([])


	async function jobs(val='pending-jobs') {

                token.value = localStorage.getItem('token')

                if (!token.value){
                        router.push('/')
                }


                const response = await fetch(`http://127.0.0.1:5000/admin/${val}`, {

                        method: 'GET',
                        headers: {
                                'Authorization': `Bearer ${token.value}`
                        }

                        })

                const data = await response.json()

                if (response.ok) {
                        Jobs.value = data.Jobs
                        console.log('Jobs data is \n', data.Jobs)

                } else {

                        alert(data.msg)
                }

        }


	const switchToPending = ()=> {
                showPending.value = true
                showApproved.value = false
                showAll.value = false

                jobs('pending-jobs')
        }

        const switchToApproved = ()=> {
                showPending.value = false
                showApproved.value = true
                showAll.value = false

                jobs('approved-jobs')
        }

        const switchToAll = ()=> {
                showPending.value = false
                showApproved.value = false
                showAll.value = true

                jobs('all-jobs')
        }


	const approveJob = async (jobId, jobType)=> {

                console.log(`jobId: ${jobId}`)
                console.log(`jobType: ${jobType}`)
                const response = await fetch(`http://127.0.0.1:5000/admin/approve-job`, {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'job_id': jobId,
                                'job_type': jobType
                        })
                })

                const data = await response.json()

                if (response.ok) {
                        Jobs.value = data.Jobs
                        if (jobType === 'pending') switchToPending()
                        else if (jobType === 'approved') switchToApproved()
                        else switchToAll()
                } else {
                        alert(`error: ${data.msg}`)
                }

        }




	const rejectJob = async (jobId, jobType)=> {

                console.log(`jobId: ${jobId}`)
                console.log(`jobType: ${jobType}`)
                const response = await fetch(`http://127.0.0.1:5000/admin/reject-job`, {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'job_id': jobId,
                                'job_type': jobType
                        })
                })

                const data = await response.json()

                if (response.ok) {
                        Jobs.value = data.Jobs
                        if (jobType === 'pending') switchToPending()
                        else if (jobType === 'approved') switchToApproved()
                        else switchToAll()
                } else {
                        alert(`error: ${data.msg}`)
                }

        }
	

	onMounted(jobs)


</script>


<template>

	
        <div>

                <div v-if="showPending">
                        <button @click='switchToApproved'>Show Approved Jobs</button>
                        <button @click='switchToAll'>Show All Jobs</button>
                </div>

                <div v-if="showApproved">
                        <button @click='switchToPending'>Show Pending Jobs</button>
                        <button @click='switchToAll'>Show All Jobs</button>
                </div>

                <div v-if="showAll">
                        <button @click='switchToApproved'>Show Approved Jobs</button>
                        <button @click='switchToPending'>Show Pending Jobs</button>
                </div>


                <h2 v-if="showPending">Jobs Pending for approval</h2>
                <h2 v-if="showApproved">Approved Jobs</h2>
                <h2 v-if="showAll">All Jobs</h2>



                <table>
                        <tr>
                                <th>Company Name</th>
				<th>Title</th>
                                <th>Description</th>
                                <th>Eligibility</th>
                                <th>Deadline</th>
                                <th>Approval Status</th>
                                <th>Job Status</th>
                                <th>Created On</th>
                                <th>Action</th>
                        </tr>

                        <tr v-for='job in Jobs'>
                                <td>{{job.companyName}}</td>
				<td>{{job.title}}</td>
                                <td>{{job.description}}</td>
                                <td>{{job.eligibility}}</td>
                                <td>{{job.deadline}}</td>
                                <td>{{job.approvalStatus}}</td>
                                <td>{{job.status}}</td>
                                <td>{{job.createdAt}}</td>

                                <td v-if='showPending'>
                                        <button @click='approveJob(job.id, "pending")'>Approve</button>
                                        <button @click='rejectJob(job.id, "pending")'>Reject</button>
                                </td>

                                <td v-if='showApproved'>

                                        <button @click='rejectJob(job.id, "approved")'>Reject</button>
                                </td>

                                <td v-if='showAll'>
                                        <button v-if="job.approvalStatus != 'approved'"  @click='approveJob(job.id, "all")'>Approve</button>

                                </td>


                        </tr>
                </table>

        </div>




</template>



<style scoped>





</style>
