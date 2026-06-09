const CACHE_NAME = 'fit-cycle-v2';

const AUDIO_FILES = [
  'audio/start_workout.mp3','audio/start.mp3','audio/done.mp3','audio/redo.mp3','audio/workout_done.mp3',
  'audio/up.mp3','audio/down.mp3',
  'audio/set_1.mp3','audio/set_2.mp3','audio/set_3.mp3','audio/set_4.mp3','audio/set_5.mp3','audio/set_6.mp3','audio/set_7.mp3','audio/set_8.mp3',
  'audio/rest_30.mp3','audio/rest_60.mp3','audio/rest_90.mp3','audio/rest_120.mp3','audio/rest_150.mp3','audio/rest_180.mp3',
  'audio/ex_chinup.mp3','audio/ex_bicep_curl.mp3','audio/ex_hammer_curl.mp3','audio/ex_db_press.mp3','audio/ex_incline_press.mp3','audio/ex_dips.mp3','audio/ex_abs.mp3',
  'audio/num_1.mp3','audio/num_2.mp3','audio/num_3.mp3','audio/num_4.mp3','audio/num_5.mp3',
  'audio/num_6.mp3','audio/num_7.mp3','audio/num_8.mp3','audio/num_9.mp3','audio/num_10.mp3',
  'audio/num_11.mp3','audio/num_12.mp3','audio/num_13.mp3','audio/num_14.mp3','audio/num_15.mp3',
  'audio/num_16.mp3','audio/num_17.mp3','audio/num_18.mp3','audio/num_19.mp3','audio/num_20.mp3'
];

const ASSETS = [
  '/',
  '/index.html',
  '/manifest.json',
  ...AUDIO_FILES
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS))
  );
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request).then(cached => {
      return cached || fetch(event.request).then(response => {
        if(response.status === 200 && response.type === 'basic') {
          const clone = response.clone();
          caches.open(CACHE_NAME).then(cache => cache.put(event.request, clone));
        }
        return response;
      });
    }).catch(() => caches.match('/index.html'))
  );
});
