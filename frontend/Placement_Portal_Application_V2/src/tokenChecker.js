export async function tokenChecker() {
	
	const token = localStorage.getItem('token');

	const response = await fetch('127.0.0.1:5000/token', {

		method: 'GET',

		headers: {

			
			Authentication: `Bearer ${token}`
		}
	});

	if (response.status === 401) {
		localStorage.removeItem('token');
		window.location.href('/');
		return;
	}

	return response;
}
