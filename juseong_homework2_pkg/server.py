import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class JuseongServer(Node):

    def __init__(self):
        # 노드 이름: JuseongServer (본인 이름 포함)
        super().__init__('JuseongServer')
        self.srv = self.create_service(AddTwoInts, 'multiply_two_ints', self.multiply_callback)
        self.get_logger().info('JuseongServer가 준비되었습니다. (곱셈 대기 중...)')

    def multiply_callback(self, request, response):
        # 요청받은 두 수(a, b)를 곱해서 결과에 저장
        # 서비스 메시지 필드명이 sum이지만, 여기에 곱한 값을 넣습니다.
        response.sum = request.a * request.b
        self.get_logger().info(f'요청 받음: {request.a} * {request.b}')
        self.get_logger().info(f'결과 반환: {response.sum}')
        return response

def main(args=None):
    rclpy.init(args=args)
    node = JuseongServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
