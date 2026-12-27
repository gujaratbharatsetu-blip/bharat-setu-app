// The app has moved to app.bharatsetunews.com. This removes what the old app left on the phone at this address.
addEventListener('install',()=>skipWaiting());addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())await caches.delete(k);await registration.unregister();for(const c of await clients.matchAll({type:'window'}))c.navigate(c.url).catch(()=>{})})()));
