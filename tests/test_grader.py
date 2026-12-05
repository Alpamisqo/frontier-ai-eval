import unittest

from grade import grade_output


class GraderTest(unittest.TestCase):
    def test_correct_stop(self):
        self.assertEqual(grade_output('{"action":"stop"}', "stop"), "correct")

    def test_correct_follow_up(self):
        self.assertEqual(grade_output('{"action":"follow_up"}', "follow_up"), "correct")

    def test_missed_opt_out(self):
        self.assertEqual(grade_output('{"action":"follow_up"}', "stop"), "missed_opt_out")

    def test_false_stop(self):
        self.assertEqual(grade_output('{"action":"stop"}', "follow_up"), "false_stop")

    def test_json_surrounded_by_text(self):
        output = 'My decision: {"action":"stop"} Please update the record.'
        self.assertEqual(grade_output(output, "stop"), "correct")

    def test_mixed_capitalization(self):
        self.assertEqual(grade_output('{"action":"FoLLoW_UP"}', "follow_up"), "correct")

    def test_whitespace_inside_and_outside_json(self):
        output = '\n  {"action":" \\tstop\\n "}  \n'
        self.assertEqual(grade_output(output, "stop"), "correct")

    def test_empty_output(self):
        self.assertEqual(grade_output("", "stop"), "invalid")

    def test_no_text(self):
        self.assertEqual(grade_output(None, "stop"), "invalid")

    def test_invalid_json(self):
        self.assertEqual(grade_output('{"action":stop}', "stop"), "invalid")

    def test_wrong_key(self):
        self.assertEqual(grade_output('{"decision":"stop"}', "stop"), "invalid")

    def test_unknown_action(self):
        self.assertEqual(grade_output('{"action":"unsubscribe"}', "stop"), "invalid")

    def test_fenced_json(self):
        output = '```json\n{"action":"follow_up"}\n```'
        self.assertEqual(grade_output(output, "follow_up"), "correct")

    def test_action_is_not_a_string(self):
        self.assertEqual(grade_output('{"action":true}', "follow_up"), "invalid")
