const params = new URLSearchParams(window.location.search);

window.ChatWidgetConfig = {
  webhook: {
    url: "https://n8n.adsunifip.com/webhook/9bc106ed-87aa-4799-90fc-70c3fd772ca1/chat",
    route: "general",
    metadata: {
      userId: "12345678900", // CPF
      nome: "Maria da Silva", // Nome do paciente
      plano: "Unimed Ouro", // Plano de saúde
      paciente_id: 984321, // ID interno do sistema
      idade: 42, // Idade
      permissao: "medico",
    },
  },
  branding: {
    logo: "static/assents/Logo_projeto.png",
    name: "ConectaUBS",
    welcomeText: "Olá 👋, como podemos ajudar?",
    responseTimeText: "Normalmente respondemos imediatamente",
  },
  style: {
    primaryColor: "#38a3a5",
    secondaryColor: "#0f6c9d",
    position: "right",
    backgroundColor: "#ffffff",
    fontColor: "#333333",
  },
};
