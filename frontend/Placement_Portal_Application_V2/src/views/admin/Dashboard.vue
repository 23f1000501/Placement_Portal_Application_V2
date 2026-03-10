<script setup>

	import { ref, reactive, onMounted } from 'vue'
        import { useRouter } from 'vue-router'

        const router = useRouter()
        const token = ref('')
        const numUsers = ref(0)
        const numStudents = ref(0)
        const numCompanies = ref(0)
        const numJobPositions = ref(0)
        const numApplications = ref(0)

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

			console.log(data)
                        numUsers.value = data.numUsers
                        numStudents.value = data.numStudents
                        numCompanies.value = data.numCompanies
                        numJobPositions.value = data.numJobPositions
                        numApplications.value = data.numApplications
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

	<div>

                <div>Total Students: {{numStudents}}</div>

                <div>Total Companies: {{numCompanies}}</div>

                <div>Total Users: {{numUsers}}</div>

                <div>Total Job Positions: {{numJobPositions}}</div>

                <div>Total Applications: {{numApplications}}</div>
        </div>


</template>





<style scoped>





</style>
