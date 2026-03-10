<script setup>
	


	import { ref, onMounted , watch } from 'vue'
	import { useRouter } from 'vue-router'

	const router = useRouter()

	const token = ref('')

	const showPending = ref(true)
	const showApproved = ref(false)
	const showAll = ref(false)
	const showSearch = ref(false)

	const Companies = ref([])
	
	const error = ref('')

	const searchName = ref('')
	const searchDescription = ref('')
	const searchLocation = ref('')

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
		showSearch.value = false

		companies('pending-companies')
	}

	const switchToApproved = ()=> {
                showPending.value = false
                showApproved.value = true
                showAll.value = false
		showSearch.value = false

                companies('approved-companies')
        }

	const switchToAll = ()=> {
                showPending.value = false
                showApproved.value = false
                showAll.value = true
		showSearch.value = false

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

	


	const searchCompany = async ()=> {
                const response = await fetch('http://127.0.0.1:5000/admin/search-company', {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'company_name': searchName.value,
                                'description': searchDescription.value,
				'location': searchLocation.value
                        })
                })

                const data = await response.json()

                if (response.ok) {
                        Companies.value = data.Companies
			showPending.value = false
			showApproved.value= false
			showAll.value = false
			showSearch.value = true
			console.log(data)
                } else {
                        alert(`error: ${data.msg}`)
                }

        }

	
	onMounted(companies)

</script>



<template>


	<div>

		<form @submit.prevent = "searchCompany">
			<input v-model='searchName'  type='text' placeholder='Company Name'>
			<input type='text' v-model='searchDescription'  placeholder='Description'>
			<input type='text' v-model='searchLocation'  placeholder='Location'>
			<input type='submit' placeholder='Submit'>
		</form>
	

	</div>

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

		<div v-if="showSearch">
                        <button @click='switchToApproved'>Show Approved Companies</button>
                        <button @click='switchToPending'>Show Pending companies</button>
			<button @click='switchToAll'>Show All companies</button>
                </div>


		<h2 v-if="showPending">Companies Pending for approval</h2>
		<h2 v-if="showApproved">Approved Companies</h2>
		<h2 v-if="showAll">All Companies</h2>
		<h2 v-if="showSearch">Search Results</h2>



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

			<tr v-for='company in Companies' :key='company.id'>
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

				<td v-if='showSearch'>
                                        <button v-if="company.approvalStatus != 'approved'"  @click='approveCompany(company.id, "approved")'>Approve</button>
                                        <button v-if="company.approvalStatus != 'rejected'"  @click='rejectCompany(company.id, "all")'>Reject</button>
                                </td>

				<td v-if='showApproved'>
                                        
                                        <button @click='rejectCompany(company.id, "approved")'>Reject</button>
                                </td>

				<td v-if='showAll'>
                                        <button v-if="company.approvalStatus != 'approved'"  @click='approveCompany(company.id, "approved")'>Approve</button>
                                        <button v-if="company.approvalStatus != 'rejected'"  @click='rejectCompany(company.id, "all")'>Reject</button>
                                </td>


			</tr>
		</table>

	</div>
				

</template>



<style scoped>


</style>
