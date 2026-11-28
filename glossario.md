# Glossário

Termos em inglês aparecem como o mercado usa. A explicação vem primeiro em português.

| Termo | Explicação |
|---|---|
| LLM | Modelo de linguagem grande. Aqui é um componente do sistema, chamado por API. |
| Token | Pedaço de texto que o modelo lê e escreve. O provedor cobra por token de entrada e de saída. |
| Janela de contexto | Quantidade máxima de tokens que o modelo lê numa chamada. |
| Não determinismo | A mesma entrada pode gerar respostas diferentes em execuções diferentes. |
| Validação de saída | Conferência da resposta do modelo contra um contrato antes de outro componente usá-la. |
| Saída estruturada | Resposta num formato que um programa lê, como JSON com campos definidos. |
| Critério de aceite | Condição verificável que diz se uma resposta serve. |
| Degrau | Nível da escada de decisão: sem modelo, chamada única, contexto montado, RAG, workflow, agente. |
| RAG | Retrieval-Augmented Generation: o sistema busca trechos numa base e os coloca no contexto antes de chamar o modelo. |
| Workflow | Sequência fixa de etapas, algumas com modelo. O código decide a ordem. |
| Agente | Sistema em que o modelo decide o próximo passo e as ferramentas que usa. |
| Benchmark | Conjunto público de testes que compara modelos numa tarefa genérica. |
| Modelo aberto | Modelo com pesos publicados, que pode rodar fora do provedor original. |
| Cascata | Padrão de custo: o modelo pequeno tenta primeiro, e o grande só recebe o que o pequeno não resolveu. |
| Roteamento | Aqui: escolher o modelo pela dificuldade ou pelo custo da entrada. |
| Latência | Tempo entre o pedido e a resposta. |
| TTFT | Time to first token: tempo até o primeiro token da resposta. |
| Streaming | Envio da resposta em partes, à medida que o modelo gera. |
| Timeout | Tempo máximo de espera antes de desistir da chamada. |
| Cache de resposta | Guardar a resposta de uma entrada repetida e devolver sem chamar o modelo. |
| Cache de prefixo | Desconto ou atalho do provedor quando o início do prompt se repete entre chamadas. |
| Processamento em lote | Batch: enviar muitas entradas para processar sem resposta imediata, em geral mais barato. |
| Limite de taxa | Rate limit: quantidade máxima de requisições ou tokens por minuto. O erro típico é 429. |
| Retry com backoff | Nova tentativa depois de uma espera que cresce a cada falha. |
| Disjuntor | Circuit breaker: depois de várias falhas seguidas, o sistema para de chamar o componente por um tempo. |
| Fallback | Caminho de reserva quando o caminho principal falha. |
| Degradação controlada | O sistema entrega menos, mas entrega, e avisa o usuário. |
| Humano no circuito | Uma pessoa confere ou decide quando o sistema não tem confiança. |
| Dependência de fornecedor | Lock-in: custo de trocar de provedor ou de modelo. |
| Versão fixada | Uso de um identificador de modelo que não muda sem aviso. |
| Rastreabilidade | Capacidade de reconstituir uma chamada: modelo, versão do prompt, parâmetros, custo, latência e identificador. |
| Minimização | Enviar ao modelo só o dado necessário para a tarefa. |
| LGPD | Lei Geral de Proteção de Dados Pessoais, Lei 13.709/2018. |
| ADR | Architecture Decision Record: registro curto de uma decisão, com contexto, alternativas e consequências. |
