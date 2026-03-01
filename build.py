import os

def create_file(filename, content):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"Created: {filename}")

# ==========================================
# 1. INDEX.HTML (The Sliding App Interface)
# ==========================================
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>MS Practical</title>
    <link rel="manifest" href="manifest.json">
    <meta name="theme-color" content="#000000">
    <link rel="icon" type="image/svg+xml" href="icon.svg">
    <style>
        * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
        body { margin: 0; padding: 0; background-color: #000000; color: #ffffff; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; overflow-x: hidden; }
        
        /* Main Header */
        .header { text-align: center; padding: 40px 20px 20px; }
        .header h1 { margin: 0; font-size: 28px; color: #a855f7; letter-spacing: 1px; }
        
        /* Screen Containers for Sliding */
        .screen { width: 100vw; height: calc(100vh - 100px); position: absolute; top: 100px; transition: transform 0.4s cubic-bezier(0.25, 0.8, 0.25, 1); }
        #main-screen { transform: translateX(0); display: flex; justify-content: center; align-content: flex-start; flex-wrap: wrap; padding: 20px; gap: 20px; }
        #section-screen { transform: translateX(100%); padding: 20px; background: #000000; }
        
        /* Circular Subject Buttons */
        .subject-btn { width: 90px; height: 90px; border-radius: 50%; background: #111; color: #a855f7; display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: bold; border: 2px solid #333; cursor: pointer; transition: all 0.2s; box-shadow: 0 4px 15px rgba(0,0,0,0.5); }
        .subject-btn:active { transform: scale(0.95); border-color: #a855f7; background: #1a1a1a; }
        
        /* Section Screen UI */
        .top-bar { display: flex; align-items: center; margin-bottom: 30px; }
        .back-btn { background: none; border: none; color: #a855f7; font-size: 18px; cursor: pointer; padding: 10px 10px 10px 0; font-weight: bold; }
        .current-subject-title { margin: 0 0 0 15px; font-size: 24px; color: #fff; }
        
        /* List Buttons */
        .list-btn { display: flex; justify-content: space-between; align-items: center; width: 100%; background: #111; border: 1px solid #222; border-radius: 12px; padding: 20px; margin-bottom: 15px; color: #fff; text-decoration: none; font-size: 18px; transition: 0.2s; }
        .list-btn:active { background: #1a1a1a; border-color: #a855f7; }
        .list-num { color: #a855f7; font-family: monospace; font-size: 14px; background: #222; padding: 4px 10px; border-radius: 20px; }

        /* PWA Install Bottom Sheet */
        #install-popup { position: fixed; bottom: -150px; left: 0; width: 100%; background: #111; border-top: 2px solid #a855f7; border-radius: 20px 20px 0 0; padding: 25px 20px; text-align: center; transition: bottom 0.4s ease-in-out; z-index: 1000; box-shadow: 0 -5px 20px rgba(168, 85, 247, 0.2); }
        #install-popup h3 { margin: 0 0 10px; color: #fff; font-size: 20px; }
        #install-popup p { margin: 0 0 20px; color: #888; font-size: 14px; }
        .install-btn { background: #a855f7; color: #000; border: none; padding: 12px 30px; font-size: 16px; font-weight: bold; border-radius: 30px; cursor: pointer; width: 100%; }
    </style>
</head>
<body>

    <div class="header">
        <h1>MS Practical</h1>
    </div>

    <div id="main-screen" class="screen">
        <div class="subject-btn" onclick="openSubject('S1')">S1</div>
        <div class="subject-btn" onclick="openSubject('S2')">S2</div>
        <div class="subject-btn" onclick="openSubject('S3')">S3</div>
        <div class="subject-btn" onclick="openSubject('S4')">S4</div>
        <div class="subject-btn" onclick="openSubject('S5')">S5</div>
        <div class="subject-btn" onclick="openSubject('S6')">S6</div>
        <div class="subject-btn" onclick="openSubject('S7')">S7</div>
        <div class="subject-btn" onclick="openSubject('S8')">S8</div>
    </div>

    <div id="section-screen" class="screen">
        <div class="top-bar">
            <button class="back-btn" onclick="goBack()">← Back</button>
            <h2 id="subject-title" class="current-subject-title">S1</h2>
        </div>
        
        <a href="#" class="list-btn" onclick="openFile(1)">Tutorial <span class="list-num">1.html</span></a>
        <a href="#" class="list-btn" onclick="openFile(2)">Seminar <span class="list-num">2.html</span></a>
        <a href="#" class="list-btn" onclick="openFile(3)">Assignment <span class="list-num">3.html</span></a>
        <a href="#" class="list-btn" onclick="openFile(4)">ICT <span class="list-num">4.html</span></a>
        <a href="#" class="list-btn" onclick="openFile(5)">MCQ <span class="list-num">5.html</span></a>
        <a href="#" class="list-btn" onclick="openFile(6)">Project <span class="list-num">6.html</span></a>
    </div>

    <div id="install-popup">
        <h3>Install MS Practical</h3>
        <p>Add to your home screen for full offline access.</p>
        <button id="btn-install" class="install-btn">Install App</button>
    </div>

    <script>
        let currentSubject = '';

        // UI Sliding Logic
        function openSubject(subject) {
            currentSubject = subject;
            document.getElementById('subject-title').innerText = subject;
            document.getElementById('main-screen').style.transform = 'translateX(-100%)';
            document.getElementById('section-screen').style.transform = 'translateX(0)';
        }

        function goBack() {
            document.getElementById('main-screen').style.transform = 'translateX(0)';
            document.getElementById('section-screen').style.transform = 'translateX(100%)';
        }

        // File Opening Logic
        function openFile(fileNumber) {
            // Automatically creates the link: e.g., "S1/6.html"
            window.location.href = currentSubject + '/' + fileNumber + '.html';
        }

        // PWA Installation Logic
        let deferredPrompt;
        window.addEventListener('beforeinstallprompt', (e) => {
            e.preventDefault();
            deferredPrompt = e;
            // Slide up the custom install popup
            document.getElementById('install-popup').style.bottom = '0';
        });

        document.getElementById('btn-install').addEventListener('click', async () => {
            document.getElementById('install-popup').style.bottom = '-150px';
            deferredPrompt.prompt();
            const { outcome } = await deferredPrompt.userChoice;
            deferredPrompt = null;
        });

        // Register Service Worker for Offline/Auto-Update
        if ('serviceWorker' in navigator) {
            navigator.serviceWorker.register('sw.js');
        }
    </script>
</body>
</html>
"""

# ==========================================
# 2. MANIFEST.JSON (The App Configuration)
# ==========================================
manifest_content = """
{
  "name": "MS Practical",
  "short_name": "MS Practical",
  "start_url": "./index.html",
  "display": "standalone",
  "background_color": "#000000",
  "theme_color": "#000000",
  "description": "SND Practical Journal Platform",
  "icons": [
    {
      "src": "icon.svg",
      "sizes": "192x192",
      "type": "image/svg+xml"
    },
    {
      "src": "icon.svg",
      "sizes": "512x512",
      "type": "image/svg+xml"
    }
  ]
}
"""

# ==========================================
# 3. SW.JS (Service Worker for Auto-Update)
# ==========================================
sw_content = """
const CACHE_NAME = 'ms-practical-v1';

// We use a Network-First strategy. 
// It always checks Cloudflare for your newest files (so you never need to reinstall).
// If you are offline, it loads the saved version from the phone's cache.

self.addEventListener('fetch', (event) => {
    event.respondWith(
        fetch(event.request)
            .then((networkResponse) => {
                return caches.open(CACHE_NAME).then((cache) => {
                    // Update the cache with the newest version silently
                    cache.put(event.request, networkResponse.clone());
                    return networkResponse;
                });
            })
            .catch(() => {
                // If phone is offline, serve from cache
                return caches.match(event.request);
            })
    );
});
"""

# ==========================================
# 4. ICON.SVG (The Purple & Black Logo)
# ==========================================
icon_content = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
    <rect width="512" height="512" fill="#000000" rx="100"/>
    <text x="50%" y="55%" font-family="Arial, sans-serif" font-weight="bold" font-size="250" fill="#a855f7" text-anchor="middle" dominant-baseline="middle" letter-spacing="-10">MS</text>
</svg>
"""

# Execute file creation
if __name__ == "__main__":
    print("Generating MS Practical PWA Files...")
    create_file("index.html", html_content)
    create_file("manifest.json", manifest_content)
    create_file("sw.js", sw_content)
    create_file("icon.svg", icon_content)
    print("\nSuccess! All 4 files have been created in the current folder.")
    print("Next step: Upload your 'SND Practical' folder to Cloudflare.")
