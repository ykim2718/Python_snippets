"""
y, 2026.9.15
argparse - common parser.py

Notes
-----
1. add_help=False 꼭 지정하기: 부모 파서를 정의할 때 add_help=False를 쓰지 않으면
   argparse.ArgumentError: argument --help/-h: conflicting option string 에러가 발생합니다.
2. 다중 상속 가능: parents=[common_parser, auth_parser]처럼 리스트에 여러 파서를 넣어 여러 그룹의 공통 옵션을
   동시에 상속받을 수도 있습니다.
"""

import argparse

# 1. 메인 파서 생성
parser = argparse.ArgumentParser(description="공통 서브 옵션 상속 예시")
subparsers = parser.add_subparsers(dest="command", required=True)

# 2. 공통 서브 옵션을 담을 부모(Base) 파서 생성 (add_help=False 필수!)
common_parser = argparse.ArgumentParser(add_help=False)
common_parser.add_argument("--output-dir", "-o", default="./dist", help="출력 디렉토리")
common_parser.add_argument("--dry-run", action="store_true", help="실제 실행 없이 시뮬레이션만 수행")

# 3. 서브파서 생성 시 parents로 공통 옵션 상속
# 'build' 서브명령 (공통 옵션 상속 + 전용 옵션 추가)
parser_build = subparsers.add_parser("build", parents=[common_parser], help="빌드 명령")
parser_build.add_argument("--target", choices=["dev", "prod"], default="dev", help="빌드 타겟")

# 'deploy' 서브명령 (공통 옵션 상속 + 전용 옵션 추가)
parser_deploy = subparsers.add_parser("deploy", parents=[common_parser], help="배포 명령")
parser_deploy.add_argument("--force", "-f", action="store_true", help="강제 배포")

# 파싱 및 결과 확인
args = parser.parse_args()
print(args)


"""
$ python main.py build -o ./build_out --target prod --dry-run
# 결과: Namespace(command='build', output_dir='./build_out', dry_run=True, target='prod')

$ python main.py deploy -o ./deploy_out --force
# 결과: Namespace(command='deploy', output_dir='./deploy_out', dry_run=False, force=True)
"""