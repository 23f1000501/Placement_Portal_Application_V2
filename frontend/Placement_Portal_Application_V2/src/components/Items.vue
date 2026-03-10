<script setup>
	const props = defineProps({
		items: Array,

		admin: Boolean,
		approve: Boolean,
		remove: Boolean,
		blacklist: Boolean,
		deactivate: Boolean,

		company: Boolean,
		shortlist: Boolean,
		reject: Boolean,
		select: Boolean,
		resume: Boolean,
		updateStatus: Boolean,

		student: Boolean,
		apply: Boolean		
		
		})
	

</script>

<template>

	<div v-if"admin">
		<div v-for="item in items" :key="item.id">
			<div v-for="(val, key) in item" :key="key">{{key}}: {{val}}</div>
			<hr />
		</div>
	</div>

</template>

<style scoped></style>
