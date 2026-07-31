// SPDX-License-Identifier: Apache-2.0
#include "grab_items.hpp"

#include <algorithm>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>

namespace grab_items {

std::vector<std::string> default_grab_list();

namespace {

std::string trim(const std::string& s) {
  size_t beg = 0;
  while (beg < s.size() && std::isspace(static_cast<unsigned char>(s[beg]))) ++beg;
  size_t end = s.size();
  while (end > beg && std::isspace(static_cast<unsigned char>(s[end - 1]))) --end;
  return s.substr(beg, end - beg);
}

bool is_valid_utf8(const std::string& s) {
  size_t i = 0;
  while (i < s.size()) {
    const unsigned char c = static_cast<unsigned char>(s[i]);
    size_t need = 0;
    if (c <= 0x7F) {
      ++i;
      continue;
    }
    if ((c & 0xE0) == 0xC0) {
      need = 1;
    } else if ((c & 0xF0) == 0xE0) {
      need = 2;
    } else if ((c & 0xF8) == 0xF0) {
      need = 3;
    } else {
      return false;
    }
    if (i + need >= s.size()) {
      return false;
    }
    for (size_t j = 1; j <= need; ++j) {
      if ((static_cast<unsigned char>(s[i + j]) & 0xC0) != 0x80) {
        return false;
      }
    }
    i += need + 1;
  }
  return true;
}

std::string sanitize_utf8(const std::string& s) {
  std::string out;
  out.reserve(s.size());
  for (size_t i = 0; i < s.size();) {
    const unsigned char c = static_cast<unsigned char>(s[i]);
    size_t len = 1;
    if (c <= 0x7F) {
      len = 1;
    } else if ((c & 0xE0) == 0xC0 && i + 1 < s.size() &&
               (static_cast<unsigned char>(s[i + 1]) & 0xC0) == 0x80) {
      len = 2;
    } else if ((c & 0xF0) == 0xE0 && i + 2 < s.size() &&
               (static_cast<unsigned char>(s[i + 1]) & 0xC0) == 0x80 &&
               (static_cast<unsigned char>(s[i + 2]) & 0xC0) == 0x80) {
      len = 3;
    } else if ((c & 0xF8) == 0xF0 && i + 3 < s.size() &&
               (static_cast<unsigned char>(s[i + 1]) & 0xC0) == 0x80 &&
               (static_cast<unsigned char>(s[i + 2]) & 0xC0) == 0x80 &&
               (static_cast<unsigned char>(s[i + 3]) & 0xC0) == 0x80) {
      len = 4;
    } else {
      ++i;
      continue;
    }
    out.append(s, i, len);
    i += len;
  }
  return out;
}

std::string json_escape_item(const std::string& s) {
  std::ostringstream oss;
  oss.put('"');
  for (unsigned char c : s) {
    if (c == '"' || c == '\\') {
      oss.put('\\');
      oss.put(static_cast<char>(c));
    } else {
      oss.put(static_cast<char>(c));
    }
  }
  oss.put('"');
  return oss.str();
}

std::string grab_list_to_json_array(const std::vector<std::string>& items) {
  std::ostringstream oss;
  oss.put('[');
  for (size_t i = 0; i < items.size(); ++i) {
    if (i > 0) oss << ", ";
    oss << json_escape_item(items[i]);
  }
  oss.put(']');
  return oss.str();
}

std::vector<std::string> parse_json_string_array(const std::string& array_body) {
  std::vector<std::string> out;
  enum class State { Outside = 0, InString, Escape };
  State st = State::Outside;
  std::string cur;
  for (size_t i = 0; i < array_body.size(); ++i) {
    char c = array_body[i];
    if (st == State::Outside) {
      if (c == '"') {
        cur.clear();
        st = State::InString;
      }
      continue;
    }
    if (st == State::Escape) {
      cur.push_back(c);
      st = State::InString;
      continue;
    }
    if (c == '\\') {
      st = State::Escape;
      continue;
    }
    if (c == '"') {
      const std::string t = trim(cur);
      if (t.empty() || !is_valid_utf8(t)) {
        return {};
      }
      out.push_back(t);
      st = State::Outside;
      continue;
    }
    cur.push_back(c);
  }
  if (st != State::Outside) {
    return {};
  }
  return out;
}

bool items_all_valid_utf8(const std::vector<std::string>& items) {
  if (items.empty()) return false;
  for (const auto& it : items) {
    if (!is_valid_utf8(it)) return false;
  }
  return true;
}

std::vector<std::string> parse_grab_list_text(const std::string& text) {
  const std::string s = trim(text);
  if (s.size() < 2 || s.front() != '[' || s.back() != ']') {
    return {};
  }
  const auto items = parse_json_string_array(s);
  if (!items_all_valid_utf8(items)) {
    return {};
  }
  return items;
}

std::vector<std::string> safe_grab_list(const std::vector<std::string>* grab_list) {
  try {
    if (!grab_list) return default_grab_list();
    if (!items_all_valid_utf8(*grab_list)) {
      return default_grab_list();
    }
    return *grab_list;
  } catch (...) {
    return default_grab_list();
  }
}

std::string memory_input_with(const std::vector<std::string>& items,
                              const std::string& user_memory_experience) {
  const std::vector<std::string> safe_items =
      items_all_valid_utf8(items) ? items : default_grab_list();
  std::ostringstream out;
  out << kMarkerGrab << grab_list_to_json_array(safe_items);
  const std::string exp = trim(sanitize_utf8(user_memory_experience));
  if (!exp.empty() && is_valid_utf8(exp)) {
    out.put('\n');
    out << kMarkerExperience << exp;
  }
  return out.str();
}

void warn(const std::string& msg) {
  std::cerr << "[grab_items] warning: " << msg << std::endl;
}

void log_use_md(const std::filesystem::path& p, const std::vector<std::string>& items) {
  std::cerr << "[grab_items] 使用 md: " << p.string() << " -> [";
  for (size_t i = 0; i < items.size(); ++i) {
    if (i > 0) std::cerr << ", ";
    std::cerr << items[i];
  }
  std::cerr << "]" << std::endl;
}

void log_use_fallback() {
  const auto d = default_grab_list();
  std::cerr << "[grab_items] 使用默认可抓清单（兜底） -> [";
  for (size_t i = 0; i < d.size(); ++i) {
    if (i > 0) std::cerr << ", ";
    std::cerr << d[i];
  }
  std::cerr << "]" << std::endl;
}

std::string read_file_to_string(const std::filesystem::path& p) {
  std::ifstream ifs(p, std::ios::binary);
  if (!ifs) return {};
  std::ostringstream oss;
  oss << ifs.rdbuf();
  return oss.str();
}

void log_file_probe(const std::filesystem::path& p, const std::string& raw) {
  std::cerr << "[grab_items] probe path=" << p.string() << " size=" << raw.size();
  if (!raw.empty()) {
    std::cerr << " head_hex=";
    const size_t n = std::min(raw.size(), size_t{16});
    for (size_t i = 0; i < n; ++i) {
      std::cerr << std::hex << std::setw(2) << std::setfill('0')
                << (static_cast<unsigned>(static_cast<unsigned char>(raw[i])) & 0xff);
    }
    std::cerr << std::dec;
  }
  std::cerr << std::endl;
}

std::vector<std::string> load_grab_list_from_file(const std::filesystem::path& p) {
  if (!std::filesystem::is_regular_file(p)) return {};
  const std::string raw = read_file_to_string(p);
  log_file_probe(p, raw);
  const auto parsed = parse_grab_list_text(raw);
  if (items_all_valid_utf8(parsed)) return parsed;
  return {};
}

}  // namespace

std::vector<std::string> default_grab_list() {
  return {u8"玩偶", u8"闹钟", u8"笔", u8"魔方"};
}

std::filesystem::path default_grab_items_path() {
  return std::filesystem::path(__FILE__).parent_path() / "grab_items.md";
}

std::vector<std::string> load_grab_list(const std::filesystem::path& path) {
  const std::filesystem::path p = path.empty() ? default_grab_items_path() : path;
  try {
    if (!std::filesystem::is_regular_file(p)) {
      warn("未找到 grab_items.md: " + p.string() + "，使用默认可抓清单");
      log_use_fallback();
      return default_grab_list();
    }
    auto items = load_grab_list_from_file(p);
    if (!items.empty()) {
      log_use_md(p, items);
      return items;
    }
    warn("grab_items.md 解析失败，使用默认可抓清单");
    log_use_fallback();
  } catch (...) {
    warn("读取 grab_items.md 异常，使用默认可抓清单");
    log_use_fallback();
  }
  return default_grab_list();
}

std::string build_memory_input_for_plan(const std::string& user_memory_experience,
                                        const std::vector<std::string>* grab_list,
                                        const std::filesystem::path& grab_items_path) {
  try {
    std::vector<std::string> items =
        grab_list ? safe_grab_list(grab_list) : load_grab_list(grab_items_path);
    std::string out = memory_input_with(items, user_memory_experience);
    if (!is_valid_utf8(out)) {
      warn("memory_input 非法 UTF-8，回退默认可抓清单");
      log_use_fallback();
      out = memory_input_with(default_grab_list(), "");
    }
    return out;
  } catch (...) {
    warn("拼接 memory_input 异常，回退默认可抓清单");
    log_use_fallback();
    return memory_input_with(default_grab_list(), "");
  }
}

}  // namespace grab_items
