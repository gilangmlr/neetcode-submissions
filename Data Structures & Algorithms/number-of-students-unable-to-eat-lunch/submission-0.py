class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        studQue = deque(students)

        i = 0
        while i < len(sandwiches):
            currSkip = 0
            while studQue[0] != sandwiches[i] and currSkip < len(studQue):
                studQue.rotate(-1)
                currSkip += 1

            if currSkip == len(studQue):
                break
            else:
                studQue.popleft()

            i += 1

        return len(sandwiches) - i

