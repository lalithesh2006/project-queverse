<p align="center">
  <img src="public/logo.png" alt="Queverse Logo" width="280" />
</p>

<h1 align="center">Queverse AI — Document Intelligence Platform</h1>

<p align="center">
  <strong>Upload. Analyze. Understand.</strong><br/>
  An AI-powered document intelligence platform that transforms static PDFs into interactive, queryable knowledge bases.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=white" alt="React 19" />
  <img src="https://img.shields.io/badge/TypeScript-5.6-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Vite-6.3-646CFF?style=for-the-badge&logo=vite&logoColor=white" alt="Vite" />
  <img src="https://img.shields.io/badge/TailwindCSS-4-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white" alt="Tailwind" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License" />
</p>

---

## 📋 Table of Contents

1. [Overview](#-overview)
2. [Screenshots](#-screenshots)
3. [Key Features](#-key-features)
4. [Architecture](#-architecture)
5. [Tech Stack](#-tech-stack)
6. [Getting Started](#-getting-started)
7. [Project Structure](#-project-structure)
8. [Pages & Routes](#-pages--routes)
9. [API Integration](#-api-integration)
10. [Design Philosophy](#-design-philosophy)
11. [Deployment](#-deployment)
12. [Contributing](#-contributing)
13. [License](#-license)

---

## 🎯 Overview

**Queverse AI** is a full-stack document intelligence platform that empowers users to upload PDF documents and instantly unlock the knowledge trapped within them. Using advanced AI capabilities including Natural Language Processing (NLP), Retrieval-Augmented Generation (RAG), and Optical Character Recognition (OCR), the platform enables users to:

- **Chat with their documents** — Ask natural-language questions and receive cited, accurate answers
- **Generate intelligent summaries** — In brief, detailed, or bullet-point formats with topic-specific focus
- **Extract keywords** — Automatically discover the most relevant topics and themes
- **Analyze sentiment & tone** — Understand the emotional valence and document classification
- **Visualize deep analytics** — Interactive charts for keyword relevance, readability, quality metrics, and sentiment distribution

The platform is designed to serve students, researchers, legal professionals, financial analysts, and any knowledge worker who deals with dense document workflows.

---

## 🔄 How It Works: Step-by-Step User Journey

For evaluators and reviewers, here is the exact flow of how a user interacts with the Queverse platform to turn static documents into actionable intelligence.

### 1. Onboarding & Authentication
The journey begins on our premium, animated landing page. Users sign up through a secure, split-screen authentication flow. 
- **Under the hood:** Passwords are validated with a real-time strength meter. The system uses JWT-based authentication for secure session management.

### 2. Document Ingestion
Once authenticated, the user enters the Dashboard and drags-and-drops a PDF, image, or text file into the upload zone.
- **Under the hood:** The file is processed. A progress bar provides real-time feedback as the text is extracted. The system supports a graceful fallback to local mock data if the backend OCR pipeline is unreachable.

### 3. AI-Powered Analysis
The user opens the document in the Analysis workspace. Here, they can trigger a **Smart Summary**.
- **User Action:** Selects summary length (Brief, Detailed, Bullets) and optional topic focus.
- **Result:** The AI streams back a concise summary using a beautiful typewriter animation effect, saving the user from reading 50+ pages.

### 4. Deep Insights & Visualization
The user navigates to the Analytics and Keywords tabs to gain a macro-understanding of the document.
- **Result:** Keywords are rendered as colorful, glowing chips with relevance bars. The Sentiment tool scores the document's tone (Positive/Neutral/Negative) and visualizes the breakdown in a pie chart. A Readability radar chart assesses complexity.

### 5. Conversational Q&A (Chat with Document)
Instead of Ctrl+F searching for terms, the user asks complex questions in the chat panel.
- **Result:** Our Retrieval-Augmented Generation (RAG) architecture finds the relevant context and synthesizes a precise answer, completely avoiding hallucinations by strictly relying on the uploaded text.

### 6. Interactive Knowledge Testing (Quizzes)
For educational or compliance documents, the user clicks "Generate Quiz".
- **Result:** The AI reads the document and constructs a multiple-choice quiz. The user answers in-app, receiving instant feedback and a confetti celebration upon success.

---

## 📸 Screenshots

### Landing Page
The marketing homepage features a custom cursor, animated hero section with a live document preview, feature cards, and a call-to-action banner. Built with custom CSS animations and a warm, premium aesthetic.

![Landing Page](screenshots/landing-page.png)

### Authentication (Register / Login)
A split-screen design with branded messaging on the left and a comprehensive form on the right. Includes real-time password strength indicators, field validation, Google OAuth placeholder, and success animations.

![Authentication](screenshots/auth.png)

### Dashboard & Document Management
The protected workspace where users manage their uploaded documents. Features a responsive sidebar, document cards, search & filter, quick-access actions, and real-time status tracking.

![Dashboard](screenshots/dashboard.png)

### AI-Powered Document Analysis
The heart of the platform — an interactive analysis workspace with glassmorphism cards, animated typewriter summaries, gradient keyword chips, sentiment gauges, and deep-dive chart visualizations (bar, radar, pie).

![Analysis](screenshots/analysis.png)

---

## ✨ Key Features

### 📄 Document Management
| Feature | Description |
|---------|-------------|
| **Multi-format Upload** | Drag-and-drop or click to upload PDFs, images (JPG/PNG), Word documents, and text files |
| **Real-time Processing** | Progress bar with live percentage tracking during upload and OCR extraction |
| **Document Library** | Searchable, filterable grid of all uploaded documents with metadata badges |
| **Document Viewer** | Built-in reader with page navigation, zoom, and annotation support |
| **Favorites & Sharing** | Bookmark important documents and generate shareable links |

### 🤖 AI Analysis Engine
| Feature | Description |
|---------|-------------|
| **Smart Summary** | Three modes — Brief (2-3 sentences), Detailed (full paragraph), Bullets (key points). Includes optional topic focus input |
| **Keyword Extraction** | AI-powered with intelligent fallback to TF-IDF when backend is offline. Displays as animated gradient chips with relevance scores |
| **Sentiment Analysis** | Classifies document tone (Positive/Neutral/Negative), assigns a confidence score, and detects tones (Formal, Analytical, Clinical, etc.) based on document type |
| **Typewriter Effect** | All AI-generated content renders with a smooth character-by-character animation |

### 💬 AI Chat (Q&A)
| Feature | Description |
|---------|-------------|
| **Conversational Interface** | Natural-language chat with streaming responses |
| **Source Citations** | Every answer references the exact page and paragraph |
| **Cross-document** | Query across multiple uploaded documents simultaneously |
| **Chat History** | Full conversation persistence per document |

### 📊 Deep Analytics
| Feature | Description |
|---------|-------------|
| **Keyword Bar Chart** | Interactive Recharts visualization of top keywords by relevance score |
| **Readability Analysis** | Horizontal bar chart mapping to reading levels (Elementary → Expert) + sentence length and vocabulary complexity meters |
| **Quality Radar** | Five-axis radar chart scoring Clarity, Coherence, Completeness, Accuracy, and Relevance |
| **Sentiment Pie Chart** | Positive/Neutral/Negative distribution with percentage labels |

### 🧪 Quiz Generator
| Feature | Description |
|---------|-------------|
| **AI-Generated Quizzes** | Generate multiple-choice and true/false questions directly from document content |
| **Configurable** | Set difficulty (Easy/Medium/Hard), question type, and count |
| **Interactive** | Answer questions in-app with instant feedback and score tracking |

### 🔒 Security & Auth
| Feature | Description |
|---------|-------------|
| **JWT Authentication** | Secure token-based sessions with auto-refresh |
| **Protected Routes** | All dashboard pages gated behind authentication |
| **Graceful Fallback** | When the backend is offline, the app automatically switches to demo mode with mock data so the UI is always explorable |

---

## 🏗 Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                       FRONTEND (This Repo)                   │
│                                                              │
│  ┌─────────┐  ┌──────────┐  ┌───────────┐  ┌─────────────┐ │
│  │  React   │  │ React    │  │ Radix UI  │  │  Recharts   │ │
│  │  Router  │  │ Context  │  │ Shadcn/UI │  │  Charts     │ │
│  └────┬─────┘  └────┬─────┘  └─────┬─────┘  └──────┬──────┘ │
│       │             │              │               │         │
│       └─────────────┴──────────────┴───────────────┘         │
│                          │                                   │
│                    Axios API Layer                            │
│                    (src/services/api.ts)                      │
│                          │                                   │
└──────────────────────────┼───────────────────────────────────┘
                           │
                     REST API Calls
                     (JWT Bearer Token)
                           │
┌──────────────────────────┼───────────────────────────────────┐
│                    BACKEND (Express.js)                       │
│                                                              │
│  ┌─────────┐  ┌──────────┐  ┌───────────┐  ┌─────────────┐ │
│  │  Auth    │  │ Document │  │  Chat /   │  │  Analysis   │ │
│  │  Routes  │  │ Upload   │  │  Q&A      │  │  Engine     │ │
│  └─────────┘  └──────────┘  └───────────┘  └─────────────┘ │
│                          │                                   │
│              ┌───────────┴───────────┐                       │
│              │   MongoDB + GridFS    │                       │
│              └───────────────────────┘                       │
└──────────────────────────────────────────────────────────────┘
```

---

## 🛠 Tech Stack

### Frontend (This Repository)
| Technology | Purpose |
|-----------|---------|
| **React 19** | Core UI framework with hooks, context, and functional components |
| **TypeScript 5.6** | Full type safety across every component and service |
| **Vite 6.3** | Lightning-fast dev server with HMR and optimized production builds |
| **React Router v7** | Client-side routing with protected route guards |
| **Tailwind CSS 4** | Utility-first styling for rapid UI development |
| **Radix UI + Shadcn/UI** | Accessible, headless component primitives (Dialog, Tabs, Dropdown, Progress, etc.) |
| **Recharts** | Responsive chart library (Bar, Pie, Radar, Line) |
| **Axios** | HTTP client with interceptors for JWT and error handling |
| **Lucide React** | Beautiful, consistent icon library |
| **Sonner** | Elegant toast notifications |
| **Canvas Confetti** | Celebration animations for quiz completions |
| **date-fns** | Lightweight date formatting |

### Backend (Separate Repository)
| Technology | Purpose |
|-----------|---------|
| **Node.js + Express** | REST API server |
| **MongoDB + Mongoose** | Document storage and metadata |
| **JWT (jsonwebtoken)** | Authentication tokens |
| **Multer + GridFS** | File upload and binary storage |
| **Google Gemini API** | AI-powered summary, Q&A, keywords, and sentiment |

---

## 🚀 Getting Started

### Prerequisites

- **Node.js** ≥ 18.x
- **npm** ≥ 9.x

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/queverse-ai.git
cd queverse-ai

# 2. Install dependencies
npm install

# 3. Start the development server
npm run dev
```

The app will be available at **http://localhost:5173**

### Environment Variables (Optional)

Create a `.env` file in the root directory to configure the backend URL:

```env
VITE_API_URL=http://localhost:5000/api
```

> **Note:** The frontend works fully in **demo mode** without a backend. All auth, document management, and analysis features gracefully fall back to mock data when the API is unreachable.

### Production Build

```bash
# Build optimized production bundle
npm run build

# Preview the production build locally
npx vite preview
```

The production bundle is output to the `dist/` directory and can be deployed to any static hosting provider.

---

## 📁 Project Structure

```
src/
├── app/
│   ├── App.tsx                    # Root component — all routes defined here
│   ├── components/
│   │   ├── Layout.tsx             # Authenticated dashboard layout (sidebar + topbar)
│   │   ├── PublicLayout.tsx       # Shared layout for public marketing pages
│   │   └── ui/                    # Shadcn/UI component library (Button, Card, Dialog, etc.)
│   ├── contexts/
│   │   ├── AuthContext.tsx        # Authentication state management
│   │   ├── ThemeContext.tsx       # Dark/Light theme provider
│   │   └── DocumentContext.tsx    # Document CRUD state management
│   ├── hooks/
│   │   └── useKeyboardShortcuts.ts # Global keyboard shortcut handler
│   ├── lib/
│   │   ├── mock-data.ts           # Comprehensive mock data for demo mode
│   │   ├── export-utils.ts        # DOCX/PDF export helpers
│   │   └── utils.ts               # Shared utility functions
│   └── pages/
│       ├── LandingPage.tsx        # Marketing homepage with custom cursor & animations
│       ├── LoginPage.tsx          # Split-screen login with validation
│       ├── RegisterPage.tsx       # Split-screen registration with password strength
│       ├── DashboardPage.tsx      # Document grid with search & filters
│       ├── UploadPage.tsx         # Drag-and-drop file upload with progress
│       ├── DocumentsPage.tsx      # Document library browser
│       ├── DocumentViewerPage.tsx # In-app document reader with AI chat panel
│       ├── AnalysisPageEnhanced.tsx # AI analysis workspace (summary, keywords, sentiment)
│       ├── QuizPage.tsx           # AI-generated quiz interface
│       ├── ComparePage.tsx        # Side-by-side document comparison
│       ├── ChatHistoryPage.tsx    # Conversation history browser
│       ├── FavoritesPage.tsx      # Bookmarked documents
│       ├── SharedPage.tsx         # Shared document links
│       ├── AnalyticsPage.tsx      # Usage analytics dashboard
│       ├── SettingsPage.tsx       # User preferences & account settings
│       ├── FeaturesPage.tsx       # Marketing — feature overview
│       ├── FeatureExtractionPage.tsx  # Marketing — OCR deep dive
│       ├── FeatureChatPage.tsx    # Marketing — AI Chat deep dive
│       ├── FeatureSecurityPage.tsx # Marketing — Security deep dive
│       ├── PricingPage.tsx        # Pricing tiers (₹0 / ₹999 / Custom)
│       ├── DocsPage.tsx           # User documentation with sidebar nav
│       ├── BlogPage.tsx           # Company blog with article cards
│       ├── AboutPage.tsx          # Company mission & contact
│       ├── PrivacyPage.tsx        # Privacy policy
│       ├── TermsPage.tsx          # Terms of service
│       └── StatusPage.tsx         # System health dashboard
├── services/
│   └── api.ts                     # Centralized Axios client with JWT interceptors
├── styles/
│   ├── index.css                  # Global styles & Tailwind directives
│   └── custom-landing.css         # Custom CSS for landing, login, register pages
└── main.tsx                       # Application entry point
```

---

## 🗺 Pages & Routes

### Public Pages (No Authentication Required)

| Route | Page | Description |
|-------|------|-------------|
| `/` | Landing Page | Marketing homepage with hero, features, CTA |
| `/login` | Login | Email/password sign-in with demo fallback |
| `/register` | Register | Account creation with validation & strength meter |
| `/features` | Features Overview | All platform capabilities at a glance |
| `/features/extraction` | OCR Deep Dive | Detailed page about extraction capabilities |
| `/features/chat` | AI Chat Deep Dive | Detailed page about the Q&A engine |
| `/features/security` | Security Deep Dive | Encryption, compliance, and data policies |
| `/pricing` | Pricing | Three tiers — Starter (₹0), Pro (₹999), Enterprise |
| `/docs` | Documentation | Getting started guide with sidebar navigation |
| `/blog` | Blog | Company news and engineering articles |
| `/about` | About | Mission, story, and contact information |
| `/privacy` | Privacy Policy | Full privacy policy |
| `/terms` | Terms of Service | Legal terms and conditions |
| `/status` | System Status | Real-time service health dashboard |

### Protected Pages (Authentication Required)

| Route | Page | Description |
|-------|------|-------------|
| `/dashboard` | Dashboard | Main workspace — document cards, search, quick actions |
| `/upload` | Upload | Drag-and-drop file upload with progress tracking |
| `/documents` | Documents Library | Browse, search, filter all uploaded documents |
| `/document/:id` | Document Viewer | Read document with integrated AI chat panel |
| `/analysis/:id` | AI Analysis | Summary, keywords, sentiment, deep analytics charts |
| `/quiz/:id` | Quiz Generator | AI-generated quizzes from document content |
| `/compare` | Compare | Side-by-side document comparison tool |
| `/history` | Chat History | Browse past AI conversations |
| `/favorites` | Favorites | Bookmarked documents |
| `/shared` | Shared | Documents shared via link |
| `/analytics` | Analytics | Usage metrics and activity dashboard |
| `/settings` | Settings | Account preferences, theme toggle, profile |

---

## 🔌 API Integration

The frontend communicates with the Express.js backend through a centralized Axios client (`src/services/api.ts`) that handles:

| Endpoint Category | Methods | Description |
|-------------------|---------|-------------|
| **Auth** | `POST /auth/register`, `POST /auth/login`, `GET /auth/me` | User authentication and profile |
| **Documents** | `POST /documents/upload`, `GET /documents/list`, `DELETE /documents/:id` | CRUD operations for document management |
| **Chat** | `POST /chat`, `GET /chat/:id/history`, `DELETE /chat/:id/clear` | AI Q&A conversations per document |
| **Analysis** | `POST /analysis/:id/summary`, `POST /analysis/:id/keywords`, `GET /analysis/:id/sentiment` | AI-powered document analysis |
| **Quiz** | `POST /chat/quiz` | AI quiz generation |
| **Health** | `GET /health`, `GET /public/stats` | System health checks |

### Graceful Fallback System

Every API call is wrapped in a `try/catch` that provides intelligent fallback behavior:

```typescript
try {
  // Attempt real API call to backend
  const res = await getSummary(docId, mode, rawText, topics);
  setAiBriefSummary(res.data.summary);
} catch (err) {
  // Smart local fallback using rawText from the document
  const sentences = rawText.split(/(?<=[.!?])\s+/);
  setAiBriefSummary(sentences.slice(0, 3).join(' '));
}
```

This ensures the application is **always functional** — even without a running backend — making it perfect for demonstrations, evaluations, and offline use.

---

## 🎨 Design Philosophy

### Visual Identity
- **Color Palette:** Warm cream backgrounds (`#f9f8f5`), rich gold accents (`#c9a96e`), deep ink text (`#1a1a1a`)
- **Typography:** Fraunces (serif) for headings, system font stack for body text
- **Dark Mode:** Full dark theme support via ThemeContext with smooth transitions

### UI/UX Principles
1. **Progressive Disclosure** — Complex features are revealed through tabs and expandable sections, never overwhelming the user
2. **Micro-animations** — Custom cursor effects, typewriter text rendering, chip fade-ins, page transitions, and confetti celebrations
3. **Glassmorphism** — Analysis cards use backdrop blur, transparency, and subtle glow effects for a premium feel
4. **Accessibility** — Built on Radix UI primitives ensuring proper ARIA labels, keyboard navigation, and focus management
5. **Responsive** — Every page is fully responsive from mobile (375px) to ultrawide (2560px+)

---

## 🌐 Deployment

### Vercel (Recommended)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel --prod
```

### Netlify

```bash
# Build the project
npm run build

# Deploy the dist/ folder to Netlify
# Or connect your Git repository for automatic deployments
```

### Docker

```dockerfile
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### SPA Routing

For all deployment targets, add a redirect rule to handle client-side routing:

```
/* → /index.html (200)
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>Built with ❤️ by the Queverse Team</strong><br/>
  <em>Transforming documents into intelligence, one page at a time.</em>
</p>