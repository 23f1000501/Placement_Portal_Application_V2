<script setup>
	


	import { ref, onMounted } from 'vue'
	import { useRouter } from 'vue-router'

	const router = useRouter()

	const token = ref('')

	const showPending = ref(true)
	const showApproved = ref(false)
	const showAll = ref(false)

	const Companies = ref([])
	
	const error = ref('')

	async function companies(val='pending-companies') {
		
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
			Companies.value = data.Companies
			console.log('Compnaies data is \n', data.Companies)	
			
		} else {
			
			error.value = data.msg
		}

		}
	

	const switchToPending = ()=> {
		showPending.value = true
		showApproved.value = false
		showAll.value = false

		companies('pending-companies')
	}

	const switchToApproved = ()=> {
                showPending.value = false
                showApproved.value = true
                showAll.value = false

                companies('approved-companies')
        }

	const switchToAll = ()=> {
                showPending.value = false
                showApproved.value = false
                showAll.value = true

                companies('all-companies')
        }

	const approveCompany = async (companyId, companyType)=> {

		console.log(`companyId: ${companyId}`)
		console.log(`companyType: ${companyType}`)
		const response = await fetch(`http://127.0.0.1:5000/admin/approve-company`, {
			method: 'POST',
			headers: {
				'Content-Type': 'application/json',
				'Authorization': `Bearer ${token.value}`
			},
			body: JSON.stringify({
				'company_id': companyId,
				'company_type': companyType
			})
		})

		const data = await response.json()

		if (response.ok) {
			Companies.value = data.companies
			if (companyType === 'pending') switchToPending()
			else if (companyType === 'approved') switchToApproved()
			else switchToAll()
		} else {
			alert(`error: ${data.msg}`)
		}

	}


	const rejectCompany = async (companyId, companyType)=> {
                const response = await fetch('http://127.0.0.1:5000/admin/reject-company', {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'company_id': companyId,
				'company_type':companyType
                        })
                })

                const data = await response.json()

                if (response.ok) {
                        Companies.value = data.companies
			if (companyType === 'pending') switchToPending()
                        else if (companyType === 'approved') switchToApproved()
                        else switchToAll()
                } else {
                        alert(`error: ${data.msg}`)
                }

        }



	
	onMounted(companies)

</script>



<template>

	<div>
		
		<div v-if="showPending">
			<button @click='switchToApproved'>Show Approved Companies</button>
			<button @click='switchToAll'>Show All companies</button>
		</div>
		
		<div v-if="showApproved">
                        <button @click='switchToPending'>Show Pending Companies</button>
                        <button @click='switchToAll'>Show All companies</button>
                </div>
		
		<div v-if="showAll">
                        <button @click='switchToApproved'>Show Approved Companies</button>
                        <button @click='switchToPending'>Show Pending companies</button>
                </div>


		<h2 v-if="showPending">Companies Pending for approval</h2>
		<h2 v-if="showApproved">Approved Companies</h2>
		<h2 v-if="showAll">All Companies</h2>



		<table>
			<tr>
				<th>Company</th>
				<th>Description</th>
				<th>Location</th>
				<th>Website</th>
				<th>HR Name</th>
				<th>HR Contact</th>
				<th>Approval Status</th>
				<th>Created On</th>
				<th>Action</th>
			</tr>

			<tr v-for='company in Companies'>
				<td>{{company.companyName}}</td>
				<td>{{company.description}}</td>
				<td>{{company.location}}</td>
				<td>{{company.website}}</td>
				<td>{{company.hrName}}</td>
				<td>{{company.hrContact}}</td>
				<td>{{company.approvalStatus}}</td>
				<td>{{company.createdAt}}</td>
				
				<td v-if='showPending'>
					<button @click='approveCompany(company.id, "pending")'>Approve</button>
					<button @click='rejectCompany(company.id, "pending")'>Reject</button>
				</td>

				<td v-if='showApproved'>
                                        
                                        <button @click='rejectCompany(company.id, "approved")'>Reject</button>
                                </td>

				<td v-if='showAll'>
                                        <button v-if="company.approvalStatus != 'approved'"  @click='approveCompany(company.id, "all")'>Approve</button>
                                        
                                </td>


			</tr>
		</table>

	</div>
				

</template>



<style scoped>


</style>
