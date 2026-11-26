# AGENTS.md — Quy chuẩn kiến trúc Solara Production

## 1. Kiến trúc & Phong cách Solara hiện đại
- **Bắt buộc** dùng `@solara.component` kết hợp `solara.reactive`, `solara.use_reactive`, `solara.use_memo`, `solara.use_effect` và `solara.Route` trên nền **Python 3.12+**.
- **Cấm tuyệt đối** kiểu viết imperative cũ của `ipywidgets` (gắn `.observe()` thủ công rời rạc) hoặc nhồi nhét toàn bộ UI và logic vào `src/main.py`.
- Giữ `src/main.py` và `src/pages/` thật mỏng: chỉ khai báo route, layout vỏ và nhúng component gốc từ `src/features/`.

## 2. Phân chia thư mục (Thin Pages + Feature-Based Hybrid)
- `src/features/<feature>/`: Mỗi nghiệp vụ là một module độc lập gồm `api/`, `components/`, `schemas/`, `services/`, `types/`.
- `src/components/ui/`: UI primitives tái sử dụng toàn app (`AppButton`, `AppCard`, ...), dùng `cn()` từ `src/utils/cn.py` để gộp class Tailwind.
- `src/app_types/`: Global API models (`ApiResponse[T]`, `PaginatedResponse[T]`). Không đặt tên thư mục là `types` để tránh đè stdlib `types`.
- `src/stores/`: Global reactive state chia sẻ xuyên route.
- `src/config/env.py`: Đọc và validate `.env` bằng `pydantic-settings` (`BaseSettings`).
- `src/lib/http_client.py`: Giao tiếp HTTP async qua `httpx.AsyncClient`.

## 3. Validation, Styling & Chất lượng Code
- Mọi form input, API payload và biến môi trường phải được validate qua **Pydantic v2**.
- Styling dùng **Tailwind CSS v4** (`@import "tailwindcss";` trong `src/styles/global.css`), biên dịch qua `@tailwindcss/cli` ra `public/assets/tailwind.css`.
- Tuân thủ strict typing (`uv run mypy src`) và lint/format (`uv run ruff check src scripts`).
- Chạy ứng dụng qua `uv run` (ví dụ `npm run dev` -> `uv run python scripts/dev.py`) đọc `PORT` từ `.env` (mặc định `5000`).
- Mọi Git commit tuân thủ **Conventional Commits** (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`...).
