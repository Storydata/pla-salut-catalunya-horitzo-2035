import { dev } from '$app/environment';
import { injectAnalytics } from '@vercel/analytics/sveltekit';
import { loadIndicators } from "$lib/data/Processed/csv-loader.js";
import {
  dataStore,
  subcategoryDataStore,
  profileDataStore,
} from "$lib/stores/stores";
import geojsonRaw from "$lib/data/Region/Regions-2decimal.geojson?raw";

// Les analítiques de Vercel només tenen sentit a Vercel: el workflow de GitHub
// Pages posa VITE_DISABLE_ANALYTICS perquè no demani un script que no existeix.
if (!import.meta.env.VITE_DISABLE_ANALYTICS) {
	injectAnalytics({
		mode: dev ? 'development' : 'production'
	});
}

export const prerender = true;
// Cada ruta es genera com a `<ruta>/index.html`: funciona igual a Vercel i a
// qualsevol hosting estàtic, sense dependre de la reescriptura d'URL.
export const trailingSlash = 'always';

// Es carrega al layout perquè les dades són compartides per totes les seccions
// i no s'han de tornar a carregar en canviar de ruta.
export async function load() {
  // Store data globally
  const geojson = JSON.parse(geojsonRaw);
  dataStore.set({
    regionsGeoJson: geojson,
  });
  // Dades dels Objectius de salut, per número d'indicador (el `numero` de
  // objectius.json). Els eixos estratègics no tenen CSV.
  const { indicators, profiles } = loadIndicators();
  subcategoryDataStore.set(indicators);
  profileDataStore.set(profiles);
}
