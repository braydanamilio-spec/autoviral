/* Canonical host only: the admin is gated at the edge (Cloudflare Access) on aistepguide.com; *.web.app / *.firebaseapp.com bypass it. */
(function(){var h=location.hostname,p=location.protocol;if((p==='https:'||p==='http:')&&h!=='aistepguide.com'&&h!=='localhost'&&h!=='127.0.0.1'){location.replace('https://aistepguide.com/admin/');throw new Error('redirect')}})();
