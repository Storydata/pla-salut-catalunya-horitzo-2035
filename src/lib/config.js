// Les dades dels CSV d'indicadors són simulades. El workflow de GitHub Pages
// (.github/workflows/deploy.yml) posa VITE_HIDE_PROVISIONAL_DATA i, aleshores,
// el visor de dades queda desactivat ("En elaboració"). En local no s'hi posa i
// el visor es mostra amb l'avís "Dades provisionals".
export const hideProvisionalData = Boolean(
  import.meta.env.VITE_HIDE_PROVISIONAL_DATA,
);
