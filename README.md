# Solara Production Template

Template chuẩn hóa cho ứng dụng web Python hiện đại với **Solara**, **Pydantic v2**, **Tailwind CSS v4** và hệ thống kiểm soát chất lượng tự động (**Mypy strict**, **Ruff**, **Prettier**, **Husky**, **Commitlint**). Tối ưu cho cả **Solo Developer** lẫn **Team Collaboration**.

---

## Tech Stack

| Thành phần | Công nghệ / Thư viện | Phiên bản (`pyproject.toml` / `package.json`) |
| --- | --- | --- |
| UI Framework | Solara (Declarative React-style Python) | `>= 1.66.3` |
| Validation & Settings | Pydantic v2 & `pydantic-settings` | `>= 2.14.4` / `>= 2.16.3` |
| HTTP Client | `httpx` (AsyncClient) | `>= 0.29.0` |
| CSS Framework | Tailwind CSS v4 + `@tailwindcss/cli` | `^4.3.5` |
| Type Checker | `mypy` (strict mode) | `>= 2.4.1` |
| Linter & Formatter (Python) | `ruff` | `>= 0.17.6` |
| Testing | `pytest` & `pytest-asyncio` | `>= 9.2.0` / `>= 1.5.0` |
| Formatter (CSS/JSON/MD) | `prettier` + `prettier-plugin-tailwindcss` | `^3.10.1` / `^0.8.1` |
| Git Hooks & Commit Lint | `husky`, `lint-staged`, `@commitlint/cli` | `^9.1.7`, `^16.4.0`, `^20.5.3` |

---

## Yêu cầu hệ thống

- **Python:** `3.12+` (được ghim trong `.python-version`)
- **uv:** Trình quản lý package & virtual environment Python tốc độ cao
- **Node.js:** `22` LTS (được ghim trong `.nvmrc`) + `npm`
- **VS Code Extensions khuyến nghị:** Tự động gợi ý khi mở workspace qua `.vscode/extensions.json` (`Ruff`, `Python`, `Mypy Type Checker`, `Tailwind CSS IntelliSense`, `Prettier`, `Even Better TOML`).

---

## Quick Start

```bash
# 1. Clone repository và di chuyển vào thư mục dự án
git clone <repo-url>
cd solara_template

# 2. Tạo file biến môi trường từ mẫu
cp .env.example .env

# 3. Cài đặt dependencies Python & Node.js
uv sync
npm install

# 4. Chạy dev server (tự động build Tailwind CSS + watch & khởi chạy Solara ở port 5000)
npm run dev
```

Truy cập ứng dụng tại: `http://localhost:5000`

---

## Biến môi trường (`.env`)

| Biến | Mặc định | Mô tả |
| --- | --- | --- |
| `PORT` | `5000` | Cổng chạy Solara server. Chỉ cần đổi giá trị này trong `.env` để đổi port toàn app. |
| `SOLARA_HOST` | `0.0.0.0` | Host bind của Solara server (`0.0.0.0` cho phép truy cập qua LAN/container). |
| `APP_ENV` | `development` | Môi trường chạy (`development`, `staging`, `production`). |
| `APP_URL` | `http://localhost:5000` | URL public của ứng dụng. |
| `API_BASE_URL` | `http://localhost:8000/api` | Base URL mặc định cho `httpx.AsyncClient` trong `src/lib/http_client.py`. |

---

## Cấu trúc thư mục & Nguyên tắc phân chia

```text
public/
├── assets/                   # Chứa tailwind.css được biên dịch & tài nguyên tĩnh
└── favicon.svg
scripts/
└── dev.py                    # Đọc PORT từ .env, watch Tailwind CSS v4 & chạy solara run
src/
├── app_types/                # Global API models (ApiResponse[T], PaginatedResponse[T])
├── components/ui/            # UI primitives tái sử dụng toàn app (AppButton, AppCard)
├── config/env.py             # Đọc & validate .env bằng pydantic-settings
├── features/                 # Chia theo nghiệp vụ (mỗi dev/team phụ trách 1 folder)
│   └── example/
│       ├── api/              # Hàm gọi API async qua httpx riêng của feature
│       ├── components/       # @solara.component nội bộ của feature
│       ├── schemas/          # Pydantic v2 schemas validate form & dữ liệu
│       ├── services/         # Reactive state (solara.reactive) & business logic
│       └── types/            # Enums / TypedDict / Dataclasses riêng của feature
├── layouts/main_layout.py    # Shell giao diện chính (AppBar, Sidebar, Tailwind CSS)
├── lib/http_client.py        # httpx.AsyncClient cấu hình sẵn base_url & error handling
├── pages/                    # CHỈ chứa các trang định tuyến mỏng
├── stores/app_store.py       # Global reactive state chia sẻ xuyên suốt ứng dụng
├── styles/global.css         # Nguồn Tailwind CSS v4 (@import "tailwindcss";)
├── utils/cn.py               # Helper gộp & loại bỏ trùng lặp class Tailwind
└── main.py                   # Entry point Solara khai báo Page & Routes gốc
```

**Nguyên tắc đặt code:**
- `src/pages/` & `src/main.py`: Chỉ khai báo route, layout vỏ và nhúng component gốc từ `src/features/`.
- `src/features/<tên_feature>/`: Đặt toàn bộ UI, state reactive, schema validation và API call của nghiệp vụ tại đây.
- `src/components/ui/`: Chỉ đặt các UI primitive dùng chung ở nhiều feature khác nhau.
- `src/stores/`: Chỉ đặt state toàn cục thực sự cần chia sẻ xuyên route (ví dụ: trạng thái sidebar, user session).

---

## Scripts có sẵn

| Lệnh | Mô tả |
| --- | --- |
| `npm run dev` | Biên dịch & watch Tailwind CSS v4, đồng thời chạy Solara server theo `PORT` trong `.env`. |
| `npm run build` | Biên dịch và minify Tailwind CSS v4 ra `public/assets/tailwind.css`. |
| `npm run preview` | Khởi chạy preview server thông qua `scripts/dev.py`. |
| `npm run type-check` | Kiểm tra kiểu dữ liệu nghiêm ngặt với `uv run mypy src`. |
| `npm run lint` | Kiểm tra lint Python với `uv run ruff check src scripts`. |
| `npm run format` | Format code Python bằng Ruff và format CSS/JSON/Markdown bằng Prettier. |

---

## Quy ước Git Commit (Conventional Commits)

Mọi commit đều được kiểm tra tự động qua **Husky** (`pre-commit` chạy `lint-staged` và `commit-msg` chạy `commitlint`):

- `feat: ...` — Thêm tính năng mới
- `fix: ...` — Sửa lỗi
- `refactor: ...` — Tái cấu trúc code không đổi hành vi
- `docs: ...` — Cập nhật tài liệu
- `chore: ...` — Cập nhật cấu hình, dependencies, tooling
