import { createRouter, createWebHistory } from 'vue-router'


import Login from "../views/Login.vue"
import Admin from "../views/Admin.vue"
import Company from "../views/Company.vue"
import Student from "../views/Student.vue"
import Register from "../views/Register.vue"

const routes = [

	{
		path: "/",
		redirect: "/login"

	},

	{
		path: "/login",
		component: Login
	},

        {
                path: "/register",
                component: Register
        },

	{
		path: '/admin',
		component: Admin,
		children : [
			{
				path: '',
				component: ()=> import ('../views/admin/Dashboard.vue')
			},

			{
				path: 'students',
				component: ()=> import ('../views/admin/Students.vue')
			},

			{
                                path: 'companies',
                                component: ()=> import ('../views/admin/Companies.vue')
                        },

			{
                                path: 'jobs',
                                component: ()=> import ('../views/admin/JobPostings.vue')
                        },

			{
                                path: 'applications',
                                component: ()=> import ('../views/admin/Applications.vue')
                        },

			
		]
	},

        {
                path: '/company',
                component: Company,
		children : [
                        {
                                path: '',
                                component: ()=> import ('../views/company/CompanyDashboard.vue')
                        },
		]
        },

        {
                path: '/student',
                component: Student,
		children : [
                        {
                                path: '',
                                component: ()=> import ('../views/student/StudentDashboard.vue')
                        },
                ]
        },

]

const router = createRouter(
	{
		history: createWebHistory(),
		routes
	})

export default router
