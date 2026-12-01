"""Lọc từ thô tục / xúc phạm trong đánh giá (tiếng Việt).

Nguyên tắc: chỉ khớp theo TỪ nguyên vẹn để tránh xóa nhầm (ví dụ "ngủ" khác "ngu", "đụng" khác "đụ").
- Danh sách có dấu: so khớp trên văn bản gốc (chữ thường).
- Danh sách viết tắt / không dấu: so khớp trên văn bản đã bỏ dấu (dm, vcl, dit me...).
Bộ lọc dựa trên danh sách nên không bắt được hết; nhân sự vẫn có thể tick xóa tay.
"""
import re
import unicodedata

# từ / cụm có dấu
ACCENTED = [
    "đụ", "địt", "đéo", "lồn", "cặc", "buồi", "đĩ", "đĩ điếm", "ngu", "đồ ngu", "óc chó", "thằng chó", "con chó đẻ",
    "đồ chó", "chó chết", "mẹ mày", "đồ khốn", "khốn nạn", "thằng khốn", "súc vật", "đồ súc sinh", "mất dạy",
    "đồ điên", "thằng điên", "con điên", "cút đi", "chết mẹ", "mả mẹ", "đần độn",
]
# viết tắt / không dấu (so khớp sau khi bỏ dấu, đ -> d)
PLAIN = [
    "dm", "dmm", "dcm", "dkm", "vcl", "vkl", "cmm", "clm", "clgt", "dit me", "dit con me", "du ma", "du me", "dm may",
    "deo", "lol", "cac", "con cac", "oc cho", "thang cho", "do cho", "cho chet", "me may", "ngu nhu", "ngu vcl",
]
# "cac" / "lol" / "deo" đứng riêng dễ nhầm với "các", "đeo" → chỉ dùng khi viết hoàn toàn không dấu trong văn bản gốc
_AMBIGUOUS_PLAIN = {"cac", "lol", "deo"}


def _strip(text: str) -> str:
    text = text.lower().replace("đ", "d")
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def _normalize(text: str) -> str:
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)                      # đmmmm -> đmm
    text = re.sub(r"(?<=\b\w)[.\-_*]+(?=\w\b)", "", text)           # đ.m -> đm
    return text


def _compile(words):
    return re.compile(r"(?<!\w)(?:" + "|".join(re.escape(w) for w in sorted(words, key=len, reverse=True)) + r")(?!\w)")


_ACC_RE = _compile(ACCENTED)
_PLAIN_RE = _compile([w for w in PLAIN if w not in _AMBIGUOUS_PLAIN])
_AMB_RE = _compile(_AMBIGUOUS_PLAIN)


def find_profanity(text: str):
    """Trả về danh sách từ thô tục tìm thấy (rỗng nếu sạch)."""
    if not text:
        return []
    low = _normalize(text.lower())
    found = [m.group(0) for m in _ACC_RE.finditer(low)]
    plain = _normalize(_strip(text))
    found += [m.group(0) for m in _PLAIN_RE.finditer(plain)]
    # từ dễ nhầm: chỉ tính khi bản gốc cũng viết không dấu đúng như vậy (không phải "các", "đeo"...)
    found += [m.group(0) for m in _AMB_RE.finditer(low)]
    return sorted(set(found))


def has_profanity(text: str) -> bool:
    return bool(find_profanity(text))
