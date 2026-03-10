<script setup>
	


	import { ref, onMounted , watch } from 'vue'
	import { useRouter } from 'vue-router'

	const router = useRouter()

	const token = ref('')

	const Students = ref([])
	
	const error = ref('')

	const searchName = ref('')
	const searchRoll = ref('')
	const searchContact = ref('')

	async function students() {
		
		token.value = localStorage.getItem('token')

		if (!token.value){
			router.push('/')
		}
		

		const response = await fetch(`http://127.0.0.1:5000/admin/students`, {
			
			method: 'GET',
			headers: {
				'Authorization': `Bearer ${token.value}`
			}

			})

		const data = await response.json()

		if (response.ok) {
			Students.value = data.Students
			console.log('Students data is \n', data.Students)	
			
		} else {
			
			error.value = data.msg
		}

	}
	


	const updateStudent = async (studentId, newStatus)=> {
                const response = await fetch('http://127.0.0.1:5000/admin/update-student', {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'student_id': studentId,
				'new_status': newStatus
                        })
                })

                const data = await response.json()

                if (response.ok) {
                        Students.value = data.Students
                } else {
                        alert(`error: ${data.msg}`)
                }

        }

	


	const searchStudent = async ()=> {
                const response = await fetch('http://127.0.0.1:5000/admin/search-student', {
                        method: 'POST',
                        headers: {
                                'Content-Type': 'application/json',
                                'Authorization': `Bearer ${token.value}`
                        },
                        body: JSON.stringify({
                                'name': searchName.value,
                                'roll': searchRoll.value,
				'contact': searchContact.value
                        })
                })

                const data = await response.json()

                if (response.ok) {
                        Students.value = data.Students
			console.log(data)
                } else {
                        alert(`error: ${data.msg}`)
                }

        }

	
	onMounted(students)

</script>



<template>


	<div>

		<form @submit.prevent = "searchStudent">
			<input v-model='searchName'  type='text' placeholder='Student Name'>
			<input type='text' v-model='searchRoll'  placeholder='Roll Number'>
			<input type='text' v-model='searchContact'  placeholder='Contact'>
			<input type='submit' placeholder='Submit'>
		</form>
	

	</div>

	<div>
		
		
		<h2>Search Results</h2>



		<table>
			<tr>
				<th>Roll</th>
				<th>Name</th>
				<th>Branch</th>
				<th>Year</th>
				<th>Contact</th>
				<th>Resume</th>
				<th>Action</th>
			</tr>

			<tr v-for='student in Students' :key='student.id'>
				<td>{{student.roll}}</td>
				<td>{{student.name}}</td>
				<td>{{student.branch}}</td>
				<td>{{student.year}}</td>
				<td>{{student.contact}}</td>
				<td><a v-if='student.resumeLink'  :href='student.resumeLink' target='_blank'>Resume</a></td>
				<td>
                                	<button v-if="student.isBlacklisted"  @click='updateStudent(student.id, "approved")'>Approve</button>
                                        <button v-if="!student.isBlacklisted"  @click='updateStudent(student.id, "blacklisted")'>Blacklist Student</button>
                                </td>

			</tr>
		</table>

	</div>
				

</template>



<style scoped>


</style>
