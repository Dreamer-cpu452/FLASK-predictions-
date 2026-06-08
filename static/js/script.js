loadCustomers();

let editId = null;

function addCustomer() {

    const customerData = {
        name: document.getElementById("name").value,
        email: document.getElementById("email").value,
        age: document.getElementById("age").value,
        income: document.getElementById("income").value,
        purchase_count: document.getElementById("purchase_count").value,
        city: document.getElementById("city").value
    };

    if (editId === null) {

        fetch('/customers', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(customerData)
        })
        .then(res => res.json())
        .then(data => {
            alert(data.message);
            loadCustomers();
            clearForm();
        });

    } else {

        fetch(`/customers/${editId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(customerData)
        })
        .then(res => res.json())
        .then(data => {
            alert(data.message);
            loadCustomers();
            clearForm();
            editId = null;
        });

    }
}

function editCustomer(id, name, email, city) {

    editId = id;

    document.getElementById("name").value = name;
    document.getElementById("email").value = email;
    document.getElementById("city").value = city;
}

function deleteCustomer(id) {

    if (confirm("Are you sure you want to delete this customer?")) {

        fetch(`/customers/${id}`, {
            method: 'DELETE'
        })
        .then(res => res.json())
        .then(data => {
            alert(data.message);
            loadCustomers();
        });

    }
}

function loadCustomers() {

    fetch('/customers')
    .then(res => res.json())
    .then(data => {

        let rows = '';

        data.forEach(customer => {

            rows += `
            <tr>
                <td>${customer.id}</td>
                <td>${customer.name}</td>
                <td>${customer.email}</td>
                <td>${customer.city}</td>

                <td>
                    <button onclick="editCustomer(${customer.id}, '${customer.name}', '${customer.email}', '${customer.city}')">
                        Edit
                    </button>

                    <button onclick="deleteCustomer(${customer.id})">
                        Delete
                    </button>
                </td>
            </tr>
            `;
        });

        document.getElementById("customerTable").innerHTML = rows;

    });
}

function clearForm() {

    document.getElementById("name").value = "";
    document.getElementById("email").value = "";
    document.getElementById("age").value = "";
    document.getElementById("income").value = "";
    document.getElementById("purchase_count").value = "";
    document.getElementById("city").value = "";
}
function predictCustomer(){

    const data = {

        age: document.getElementById("age").value,
        income: document.getElementById("income").value,
        purchase_count: document.getElementById("purchase_count").value

    };

    fetch('/predict_customer', {

        method: 'POST',

        headers: {
            'Content-Type': 'application/json'
        },

        body: JSON.stringify(data)

    })

    .then(res => res.json())

    .then(data => {

        if(data.prediction === 1){

            document.getElementById("predictionResult").innerHTML =
            "⭐ VIP Customer";

        } else {

            document.getElementById("predictionResult").innerHTML =
            "👤 Normal Customer";

        }

    });

}