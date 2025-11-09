if (document.getElementById("default-table") && typeof simpleDatatables.DataTable !== 'undefined') {
    const dataTable = new simpleDatatables.DataTable("#default-table", {
        searchable: false,
        perPageSelect: false
    });
    dataTable.wrapperDOM.classList.add("container", "mx-auto", "px-4", "py-2");
    dataTable.containerDOM.classList.add("rounded-lg", "bg-white", "dark:bg-gray-800", "shadow-md");
    const thead = document.querySelector("#default-table thead");
    if (thead) thead.classList.add("bg-gray-200!", "dark:bg-gray-700!");
    const sortable_btn = document.querySelectorAll(".datatable-sorter");
    if (sortable_btn) {
        sortable_btn.forEach((each_btn) => each_btn.classList.add("normal-case!"));
    }
}