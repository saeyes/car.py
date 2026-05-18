import math

# 차량 제동거리 계산 함수
def braking_distance(speed_kmh,
                      reaction_time,
                      mu,
                      slope_degree,
                      mass):

    g = 9.81  # 중력가속도

    # km/h → m/s 변환
    speed = speed_kmh / 3.6

    # 경사각 변환
    theta = math.radians(slope_degree)

    # 반응거리
    reaction_distance = speed * reaction_time

    # =========================
    # 마찰력 계산
    # F = μmgcosθ
    # =========================
    friction_force = mu * mass * g * math.cos(theta)

    # =========================
    # 경사 방향 중력
    # mg sinθ
    # =========================
    gravity_force = mass * g * math.sin(theta)

    # =========================
    # 실제 감속 힘
    # =========================
    braking_force = friction_force - gravity_force

    # =========================
    # 뉴턴의 운동법칙
    # a = F / m
    # =========================
    deceleration = braking_force / mass

    # 위험 조건
    if deceleration <= 0:
        print("⚠ 위험: 제동이 어려운 조건입니다.")
        return

    # =========================
    # 제동거리 계산
    # =========================
    brake_distance = (speed ** 2) / (2 * deceleration)

    # 총 정지거리
    total_distance = reaction_distance + brake_distance

    # =========================
    # 결과 출력
    # =========================
    print("\n===== 차량 제동거리 계산 결과 =====")
    print(f"차량 질량: {mass} kg")
    print(f"초기 속도: {speed_kmh} km/h")
    print(f"반응거리: {reaction_distance:.2f} m")
    print(f"제동거리: {brake_distance:.2f} m")
    print(f"총 정지거리: {total_distance:.2f} m")


# =========================
# 사용자 입력
# =========================

speed = float(input("차량 속도(km/h): "))
reaction_time = float(input("운전자 반응 시간(초): "))
mu = float(input("마찰계수 입력 (건조 0.7 / 젖은 도로 0.4 / 빙판 0.1): "))
slope = float(input("도로 경사도(도, 내리막은 양수): "))
mass = float(input("차량 질량(kg): "))

# 함수 실행
braking_distance(speed, reaction_time, mu, slope, mass)
