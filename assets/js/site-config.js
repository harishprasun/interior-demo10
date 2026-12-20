/*!
 * SITE CONFIGURATION — central defaults for every page.
 * Per-customer values come from data/customers.xlsx (one row per customer) and
 * override these defaults when the site is opened with ?c=<customer-slug>.
 * Published dashboard edits are stored in data/sites/<slug>.json.
 */
window.SITE_CONFIG = Object.freeze({
  defaultTenant: "kalpa-demo",            // shown when no ?c= is given
  customersWorkbook: "data/customers.xlsx", // Excel file with one row per customer
  customersSheet: "Customers",
  // Hosts allowed to render the site. Copies served from any other host are blanked out.
  // Add your GitHub Pages host (e.g. "yourname.github.io") and any custom domain.
  allowedHosts: ["localhost", "127.0.0.1", "*.github.io"],
  allowFileProtocol: true,               // set false before sharing demos, so saved copies do not open
  publishEndpoint: "",                   // Cloudflare Worker URL (see worker/README.md); empty = export mode
  // Optional free form service (e.g. "https://formspree.io/f/xxxx"). Empty = WhatsApp / email only.
  formEndpoint: "",
  business: {
    name: "Kalpa Interiors",
    tagline: "Considered interiors for modern Indian living",
    owner: "[Founder / Principal Designer]",
    phone: "+91 90000 00000",
    whatsapp: "919000000000",
    email: "hello@example.com",
    address: "[Your street address], RS Puram, Coimbatore, Tamil Nadu 641002",
    city: "Coimbatore",
    state: "Tamil Nadu",
    areas: "RS Puram, Race Course, Saibaba Colony, Peelamedu, Saravanampatti, Vadavalli, Singanallur, Gandhipuram, Kovaipudur, Thudiyalur",
    hours: "Mon–Sat, 9:30 AM – 7:00 PM",
    maps_url: "https://www.google.com/maps/search/?api=1&query=RS+Puram+Coimbatore",
    maps_query: "RS Puram, Coimbatore, Tamil Nadu",
    facebook: "https://www.facebook.com/",
    instagram: "https://www.instagram.com/",
    youtube: "https://www.youtube.com/",
    pinterest: "https://www.pinterest.com/",
    linkedin: "https://www.linkedin.com/",
    showreel_youtube_id: "3vsHNdE2LH0",
    hero_video_desktop: "",
    hero_video_mobile: ""
  },
  theme: {
    primary: "#8a6a3a", accent: "#c9a96e", ink: "#1b1a17", bg: "#f8f6f1", sand: "#efe9df", dark: "#161512",
    font_heading: "Teko", font_body: "Poppins"
  },
  // Fonts offered in the dashboard (all free Google Fonts). Value = weights to load.
  fonts: { "Teko": "300;400;500;600", "Marcellus": "400", "Cormorant Garamond": "400;500;600", "Playfair Display": "400;500;600", "Cinzel": "400;500;600", "DM Serif Display": "400",
           "Fraunces": "400;500;600", "Libre Baskerville": "400;700", "Prata": "400", "Jost": "300;400;500;600", "Outfit": "300;400;500;600",
           "Manrope": "400;500;600", "DM Sans": "400;500;600", "Inter": "400;500;600", "Mulish": "400;500;600", "Lato": "300;400;700", "Poppins": "300;400;500;600" },
  plan: { images: 200, videos: 30, storage_mb: 1024 },
  // Required media sizes (width x height) per device. Uploads are checked against these.
  mediaSizes: { d: [1600, 1000], t: [1024, 768], m: [720, 900] },
  videoSizes: { d: [1920, 1080], m: [1080, 1350] }
});
