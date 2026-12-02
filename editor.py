class Editor:

    def __init__(self, move_step, resize_step):

        self.move_step = move_step
        self.resize_step = resize_step

    def move_left(self, box):
        box.move(-self.move_step, 0)
        box.clip()

    def move_right(self, box):
        box.move(self.move_step, 0)
        box.clip()

    def move_up(self, box):
        box.move(0, -self.move_step)
        box.clip()

    def move_down(self, box):
        box.move(0, self.move_step)
        box.clip()

    def grow_width(self, box):
        box.resize(self.resize_step, 0)
        box.clip()

    def shrink_width(self, box):
        box.resize(-self.resize_step, 0)
        box.clip()

    def grow_height(self, box):
        box.resize(0, self.resize_step)
        box.clip()

    def shrink_height(self, box):
        box.resize(0, -self.resize_step)
        box.clip()

    def save_state(self, state):
        state.undo_stack.append(state.active_box.copy())

    def undo(self, state):

        if not state.undo_stack:
            return

        state.boxes[state.current_box] = state.undo_stack.pop()
