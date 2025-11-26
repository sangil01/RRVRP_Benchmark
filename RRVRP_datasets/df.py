import os
import re

# ==========================================
# 사용자 설정 경로
# ==========================================
SRC_ROOT_NAME = "data_real_Random Staging"
DST_ROOT_NAME = "data_Real"

# 추출할 파라미터 헤더 목록
TARGET_KEYS = [
    "maxroutehrs", 
    "pretrip", 
    "posttrip", 
    "staging_srvc_tm", 
    "tandem_time_sec"
]

# ==========================================
# 유틸리티 함수
# ==========================================

def transform_params_content(content):
    """
    탭(\t)으로 구분된 데이터에서 특정 컬럼만 추출합니다.
    """
    lines = content.strip().split('\n')
    
    if len(lines) < 2:
        return None

    # [수정] split() 대신 split('\t')을 사용하여 탭 기준으로만 자름
    # 공백이 포함된 헤더(예: 'job id')가 쪼개지는 것을 방지
    headers = lines[0].strip().split('\t')
    values = lines[1].strip().split('\t')

    new_headers = []
    new_values = []

    for key in TARGET_KEYS:
        # 헤더 리스트에 키가 있는지 확인
        if key in headers:
            idx = headers.index(key)
            # 인덱스 매칭 확인 (값 리스트 범위 내인지)
            if idx < len(values):
                new_headers.append(key)
                new_values.append(values[idx])
            else:
                # 디버깅용: 키는 찾았으나 값이 없는 경우
                print(f"Warning: Found header '{key}' but value is missing at index {idx}")
    
    if not new_headers:
        return None

    result_header_str = "\t".join(new_headers)
    result_value_str = "\t".join(new_values)
    
    return f"{result_header_str}\n{result_value_str}"

def process_params_transfer():
    current_dir = os.getcwd()
    src_root_path = os.path.join(current_dir, SRC_ROOT_NAME)
    dst_root_path = os.path.join(current_dir, DST_ROOT_NAME)

    if not os.path.exists(src_root_path):
        print(f"Error: Source folder '{SRC_ROOT_NAME}' not found.")
        return

    # 1. 소스 폴더 목록 가져오기 (숫자로 된 폴더만)
    src_subfolders = []
    for f in os.listdir(src_root_path):
        full_path = os.path.join(src_root_path, f)
        if os.path.isdir(full_path) and f.isdigit():
            src_subfolders.append(f)
            
    # 숫자 오름차순 정렬
    src_subfolders.sort(key=int)

    print(f"Found {len(src_subfolders)} numeric folders. Starting transfer...")

    # 2. 순서대로 매칭하여 복사
    for idx, src_folder_name in enumerate(src_subfolders, start=1):
        dst_folder_name = f"B{idx}"
        
        src_folder_path = os.path.join(src_root_path, src_folder_name)
        dst_folder_path = os.path.join(dst_root_path, dst_folder_name)
        
        src_file_path = os.path.join(src_folder_path, "params.txt")
        dst_file_path = os.path.join(dst_folder_path, "params.txt")

        if not os.path.exists(src_file_path):
            print(f"[Skip] Missing params.txt in {src_folder_name}")
            continue

        if not os.path.exists(dst_folder_path):
            os.makedirs(dst_folder_path, exist_ok=True)

        try:
            with open(src_file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            new_content = transform_params_content(content)

            if new_content:
                with open(dst_file_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"[OK] {src_folder_name} -> {dst_folder_name}/params.txt")
            else:
                print(f"[Warning] Could not parse content in {src_folder_name} (Check delimiter or keys)")

        except Exception as e:
            print(f"[Error] Failed processing {src_folder_name}: {e}")

# ==========================================
# 메인 실행
# ==========================================
if __name__ == "__main__":
    process_params_transfer()