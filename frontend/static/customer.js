document.addEventListener("DOMContentLoaded", function() {
  const tableBody = document.getElementById("customer-body");
  const modal = document.getElementById("modal");
  const modalTitle = document.getElementById("modal-title");
  const closeModal = document.getElementById("close-modal");
  const addBtn = document.getElementById("add-btn");
  const form = document.getElementById("customer-form");

  let editingID = null;

  // Hiển thị modal
  function openModal(title) {
    modalTitle.textContent = title;
    modal.style.display = "block";
  }

  // Ẩn modal
  function hideModal() {
    modal.style.display = "none";
    form.reset();
    editingID = null;
  }

  closeModal.onclick = hideModal;
  window.onclick = function(event) {
    if (event.target == modal) hideModal();
  };

  addBtn.onclick = function() {
    editingID = null;
    form.reset();
    openModal("Add Customer");
    document.getElementById("customerID").readOnly = false;
  };

  // Load customers
  async function loadCustomers() {
    const res = await fetch("/customers/api");
    const customers = await res.json();

    tableBody.innerHTML = "";
    customers.forEach(c => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${c.customerID || ""}</td>
        <td>${c.customerName || ""}</td>
        <td>${c.phone || ""}</td>
        <td>${c.city || ""}</td>
        <td>${c.country || ""}</td>
        <td>${c.creditLimit || ""}</td>
        <td>
          <button onclick="editCustomer('${c.customerID}')">✏️ Edit</button>
          <button onclick="deleteCustomer('${c.customerID}')">🗑️ Delete</button>
        </td>
      `;
      tableBody.appendChild(row);
    });
  }

  // Submit form (Create or Update)
  form.addEventListener("submit", async function(e) {
    e.preventDefault();

    const customer = {
      customerID: document.getElementById("customerID").value || undefined,
      customerNumber: parseInt(document.getElementById("customerNumber").value) || null,
      customerName: document.getElementById("customerName").value,
      contactFirstName: document.getElementById("contactFirstName").value,
      contactLastName: document.getElementById("contactLastName").value,
      phone: document.getElementById("phone").value,
      address: document.getElementById("address").value,
      city: document.getElementById("city").value,
      country: document.getElementById("country").value,
      creditLimit: parseFloat(document.getElementById("creditLimit").value) || null
    };

    if (editingID) {
      await fetch(`/customers/${editingID}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(customer)
      });
    } else {
      await fetch("/customers/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(customer)
      });
    }

    hideModal();
    loadCustomers();
  });

  // Expose edit/delete to window
  window.editCustomer = async function(id) {
    const res = await fetch(`/customers/${id}`);
    const c = await res.json();

    editingID = c.customerID;
    document.getElementById("customerID").value = c.customerID || "";
    document.getElementById("customerID").readOnly = true;
    document.getElementById("customerNumber").value = c.customerNumber || "";
    document.getElementById("customerName").value = c.customerName || "";
    document.getElementById("contactFirstName").value = c.contactFirstName || "";
    document.getElementById("contactLastName").value = c.contactLastName || "";
    document.getElementById("phone").value = c.phone || "";
    document.getElementById("address").value = c.address || "";
    document.getElementById("city").value = c.city || "";
    document.getElementById("country").value = c.country || "";
    document.getElementById("creditLimit").value = c.creditLimit || "";

    openModal("Edit Customer");
  };

  window.deleteCustomer = async function(id) {
    if (confirm("Are you sure you want to delete this customer?")) {
      await fetch(`/customers/${id}`, { method: "DELETE" });
      loadCustomers();
    }
  };

  // Load initial data
  loadCustomers();
});
