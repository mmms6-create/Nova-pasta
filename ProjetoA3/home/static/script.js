window.onload = function () {
    alert("Bem-vindo ao sistema!");
}

let links = document.querySelectorAll("a");

links.forEach(function(link) {

    link.addEventListener("click", function() {

        let pagina = this.textContent;

        alert("Você está acessando: " + pagina);

    });

});