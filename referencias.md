# Referências

## Básica

- LU, Qinghua et al. *A Taxonomy of Foundation Model based Systems through the Lens of Software Architecture*. arXiv, 2023. https://arxiv.org/abs/2305.05352
- CHEN, Lingjiao; ZAHARIA, Matei; ZOU, James. *FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance*. arXiv, 2023. https://arxiv.org/abs/2305.05176
- SCULLEY, D. et al. *Hidden Technical Debt in Machine Learning Systems*. NIPS 2015. https://proceedings.neurips.cc/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf

## Complementar

- ONG, Isaac et al. *RouteLLM: Learning to Route LLMs with Preference Data*. arXiv, 2024. https://arxiv.org/abs/2406.18665
- CHEN, Lingjiao; ZAHARIA, Matei; ZOU, James. *How is ChatGPT's behavior changing over time?*. arXiv, 2023. https://arxiv.org/abs/2307.09009
- SUBRAMANIAM, Bharani; FOWLER, Martin. *Emerging Patterns in Building GenAI Products*. martinfowler.com, 2025. https://martinfowler.com/articles/gen-ai-patterns/
- YAN, Eugene et al. *What We've Learned From A Year of Building with LLMs*. Applied LLMs, 2024. https://applied-llms.org/
- BARBERÁ, Isabel. *AI Privacy Risks & Mitigations: Large Language Models (LLMs)*. EDPB, 2025. https://www.edpb.europa.eu/our-work-tools/our-documents/support-pool-experts-projects/ai-privacy-risks-mitigations-large_en
- BRASIL. ANPD. *Radar Tecnológico nº 3: IA Generativa*. 2024. https://www.gov.br/anpd/pt-br/centrais-de-conteudo/documentos-tecnicos-orientativos/radar_tecnologico_ia_generativa_anpd.pdf

## Uso por aula

| Aula | Referências |
|---|---|
| 1 | Lu et al.; Sculley et al. (o código do modelo é a menor parte do sistema) |
| 2 | Lu et al.; Subramaniam e Fowler |
| 3 | FrugalGPT; RouteLLM |
| 4 | FrugalGPT; Applied LLMs (cache, modelo menor que resolve) |
| 5 | Chen et al. (mudança de comportamento ao longo do tempo); Applied LLMs (versão fixada e fallback) |
| 6 | Barberá (risco por fluxo de dado, sob a lei europeia); ANPD (leitura pela LGPD) |

## Documentação das ferramentas

Consultadas em 26/11/2026; raciocínio, cache de prefixo e temperatura conferidos de novo em 27/11/2026. Preço e limite mudam: confira antes de usar.

- Groq, modelos e preços: https://console.groq.com/docs/models
- Groq, limites de taxa: https://console.groq.com/docs/rate-limits
- Groq, descontinuação de modelos: https://console.groq.com/docs/deprecations
- Groq, compatibilidade com a API da OpenAI, onde temperatura 0 vira 1e-8: https://console.groq.com/docs/openai
- Groq, raciocínio, que entra nos tokens de saída: https://console.groq.com/docs/reasoning
- Groq, cache de prefixo, com 50% de desconto na entrada em cache: https://console.groq.com/docs/prompt-caching
- Google, preços da API Gemini: https://ai.google.dev/gemini-api/docs/pricing
- Google, compatibilidade com a API da OpenAI: https://ai.google.dev/gemini-api/docs/openai
