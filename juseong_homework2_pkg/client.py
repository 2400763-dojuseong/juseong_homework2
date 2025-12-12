import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class JuseongClient(Node):

    def __init__(self):
        # 노드 이름: JuseongClient (본인 이름 포함)
        super().__init__('JuseongClient')
        self.cli = self.create_client(AddTwoInts, 'multiply_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('서버(JuseongServer)를 찾는 중...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    node = JuseongClient()

    # 터미널 인자로 숫자 2개를 받지 않았다면 기본값 3, 4로 테스트
    if len(sys.argv) != 3:
        x = 3
        y = 4
        node.get_logger().info(f'숫자 입력이 없어 기본값 {x}, {y}를 전송합니다.')
    else:
        x = int(sys.argv[1])
        y = int(sys.argv[2])

    response = node.send_request(x, y)
    node.get_logger().info(f'서버로부터 받은 결과: {response.sum}')

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
