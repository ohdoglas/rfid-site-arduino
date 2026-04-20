function entrar() {
  document.getElementById("msg").innerText = "Aguardando cartão...";

  const intervalo = setInterval(() => {
    fetch("/login")
      .then(res => res.json())
      .then(data => {
        if (data.status === "ok") {
          document.getElementById("msg").innerText = "Bem-vindo, " + data.nome;
          clearInterval(intervalo);
        }
        if (data.status === "negado") {
          document.getElementById("msg").innerText = "Acesso negado";
          clearInterval(intervalo);
        }
      });
  }, 800);
}
