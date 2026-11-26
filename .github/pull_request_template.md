## Mô tả thay đổi

<!-- Tóm tắt ngắn gọn mục đích của PR và các thay đổi chính -->

## Loại thay đổi

- [ ] `feat`: Tính năng mới
- [ ] `fix`: Sửa lỗi
- [ ] `refactor`: Tái cấu trúc code
- [ ] `docs`: Cập nhật tài liệu
- [ ] `chore`: Cấu hình / tooling / dependencies

## Checklist trước khi merge

- [ ] `npm run type-check` (`uv run mypy src`) pass không lỗi
- [ ] `npm run lint` (`uv run ruff check src scripts`) pass không lỗi
- [ ] `npm run build` biên dịch Tailwind CSS v4 thành công
- [ ] Đã kiểm tra giao diện thực tế qua `npm run dev` trên port cấu hình trong `.env`
