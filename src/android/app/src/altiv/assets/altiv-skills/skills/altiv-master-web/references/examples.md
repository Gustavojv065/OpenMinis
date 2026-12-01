# Exemplos de coordenação econômica

## A: Melhorar landing ALTIV Studio existente
Objetivo: reduzir lacunas do Hero, melhorar tipografia e 3D CSS.
Skills: `altiv-premium-web`, `altiv-3d-motion`; adicionar `altiv-qa-accessibility` na validação.
Plano: inspecionar sem editar -> autorização de escrita no workspace específico -> ajustar CSS sem mudar stack -> build -> abrir `localhost:5173` se o servidor estiver ativo -> revisar no mobile -> relatório. Não fazer deploy sem nova autorização.

## B: Criar novo site para escritório
Skills: `altiv-design-system` + `altiv-frontend-react`; mídia e SEO quando necessário.
Brief: serviços reais, público, contatos autorizados, objetivos, identidade. Nunca inventar avaliações, endereço nem especialização profissional.

## C: Construir SaaS multiempresa
Skills: `altiv-frontend-react` + `altiv-backend-api` + `altiv-supabase-security`, depois `altiv-qa-accessibility`.
Comece pela modelagem e isolamento, defina políticas RLS e testes de acesso cruzado antes de disponibilizar dados. Banco real só com autorização específica.

## D: Melhorar performance do PWA
Skills: `altiv-seo-performance` + `altiv-qa-accessibility`; `altiv-frontend-react` só para correção localizada.
Não redesenhe toda a interface se o pedido for apenas performance.

## E: Publicar na Vercel
Skills: `altiv-github-vercel-release` + `altiv-qa-accessibility`.
Identifique a conta/owner/repo explícito, cheque branch/remote, revisão e testes. Só executar ações remotas aprovadas. Entregar link real de preview/deploy verificado, nunca inventar URLs.
