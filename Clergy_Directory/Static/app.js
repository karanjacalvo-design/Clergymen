function deleteClergy(id) {
    if (confirm('Are you sure you want to delete this clergy member?')) {
        fetch(`/api/clergy/${id}`, {
            method: 'DELETE',
        })
        .then(response => {
            if (response.ok) {
                // Refresh the table
                fetchClergy();
            } else {
                console.error('Delete failed');
            }
        })
        .catch(error => console.error('Error:', error));
    }
}