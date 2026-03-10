const API = "http://127.0.0.1:8000";

async function loadVendors() {
    const res = await fetch(`${API}/vendors`);
    const vendors = await res.json();
    const select = document.getElementById("vendorSelect");

    vendors.forEach(v => {
        select.innerHTML += `<option value="${v.id}">${v.name}</option>`;
    });
}

async function loadProducts() {
    const res = await fetch(`${API}/products`);
    return await res.json();
}

async function addRow() {
    const products = await loadProducts();
    const row = document.createElement("tr");

    row.innerHTML = `
        <td>
            <select class="form-control product">
                ${products.map(p => `<option value="${p.id}">${p.name}</option>`)}
            </select>
        </td>
        <td><input type="number" class="form-control qty" value="1"></td>
        <td><button class="btn btn-danger" onclick="this.parentElement.parentElement.remove()">X</button></td>
    `;

    document.querySelector("#itemsTable tbody").appendChild(row);
}

async function submitPO() {
    const items = [];
    document.querySelectorAll("#itemsTable tbody tr").forEach(row => {
        items.push({
            product_id: row.querySelector(".product").value,
            quantity: row.querySelector(".qty").value
        });
    });

    const data = {
        reference_no: document.getElementById("ref").value,
        vendor_id: document.getElementById("vendorSelect").value,
        items: items
    };

    await fetch(`${API}/purchase-orders`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    alert("PO Created Successfully");
}

loadVendors();