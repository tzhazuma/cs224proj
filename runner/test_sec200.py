"""Offline regression tests. No API key, internet or GPU needed."""
import json
from threading import Event
from unittest import TestCase, main
from unittest.mock import MagicMock, patch
from sec200_matrix import Budget, apply_edits, call, encode, load, request_body, decode, available_cny
from sec200_summary import assess, paired, detection_scores


class Sec200Tests(TestCase):
    def test_frozen_rows(self):
        for task, available, ntest in [("repair",195,180), ("detection",156,160)]:
            rows = load(task)
            self.assertEqual(len(rows),200)
            self.assertEqual(sum(bool(x["context"]) for x in rows),available)
            self.assertEqual(sum(x["split"]=="test" for x in rows),ntest)
            x=next(r for r in rows if r["context"])
            for enabled in [True,False]:
                body=request_body(task,"pro","on","on" if enabled else "off",x)
                content=body["messages"][1]["content"]
                self.assertEqual(content, ("Context:\n"+x["context"]+"\n\nFunction:\n" if enabled else "")+x["code"])
                self.assertEqual(body["reasoning_effort"],"high")

    def test_edits_and_scores(self):
        row={"code":"int f(){return 1;}","fixed":"int f(){return 2;}"}
        obj={"edits":[dict(old="1",new="2")]}
        patch_code=apply_edits(row["code"],obj)
        for v,expected in [(patch_code,"pass"),("int f() { return 2; }","pass"),
                           ("int f(){return 3;}","review"),(row["code"],"fail")]:
            self.assertEqual(assess(row,dict(status="ok",fixed_code=v))[0],expected)
        self.assertEqual(assess(row,dict(status="truncated"))[0],"no_submission")
        with self.assertRaises(ValueError):
            apply_edits("11",obj)
        with self.assertRaises(ValueError):
            apply_edits("1",dict(edits=obj["edits"]*2))

    def test_pairing(self):
        rows=[dict(label=True,code="a",context="c",split="dev"),
              dict(label=False,code="b",context="",split="test")]
        off={0:dict(pred=None,status="truncated"),1:dict(pred=False,status="ok")}
        on={0:dict(pred=True,status="ok"),1:dict(pred=True,status="ok")}
        self.assertEqual(paired("detection",rows,off,on)["gained"],1)
        self.assertEqual(paired("detection",rows,off,on)["n"],1)
        scores=detection_scores(list(zip(rows,off.values())))
        self.assertEqual(scores["strict"]["accuracy"],0.5)
        self.assertEqual(scores["valid_only"]["accuracy"],1.0)

    def test_shared_limit(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        with TemporaryDirectory() as d:
            path=Path(d)/"budget.sqlite"
            a,b=Budget(50,path),Budget(50,path)
            body=request_body("repair","pro","on","off",{"code":"a"})
            self.assertEqual(body["max_tokens"],32768)
            self.assertEqual(request_body("detection","flash","off","off",{"code":"b"})["max_tokens"],8192)
            payload=encode(body)
            first=a.reserve(payload)
            while b.reserve(payload):
                pass
            self.assertIsNone(Budget(100,path).reserve(payload))
            a.settle(*first,dict(prompt_tokens=10,completion_tokens=20))
            self.assertIsNotNone(Budget(50,path).reserve(payload))

    def test_budget_and_402(self):
        b=Budget(0.4)
        body=encode(request_body("detection","flash","on","off",{"code":"a"}))
        reservation=b.reserve(body)
        self.assertIsNone(b.reserve(body))
        b.settle(*reservation,dict(prompt_tokens=10,completion_tokens=5))
        self.assertIsNotNone(b.reserve(body))
        mock=MagicMock()
        mock.getresponse.return_value.status=402
        stop=Event()
        with patch("sec200_matrix.local") as local:
            local.conn=mock
            r=call("detection",{},body,"test-key",stop,Budget(1))
            self.assertTrue(stop.is_set())
            self.assertEqual(r["error"],"HTTP_402")
            self.assertIsNone(call("detection",{},body,"test-key",stop,Budget(1)))
            self.assertEqual(mock.request.call_count,1)
        with patch("sec200_matrix.http.client.HTTPSConnection",create=True) as conn:
            resp=conn.return_value.getresponse.return_value
            resp.status=200
            resp.read.return_value=b'{"is_available":false}'
            with self.assertRaises(SystemExit):
                available_cny("fake")

    def test_privacy_and_parsing(self):
        raw=json.dumps(dict(model="deepseek-flash",choices=[dict(finish_reason="stop",
              message=dict(content='{"is_vulnerable":false}',reasoning_content="hidden"))]))
        answer=decode(raw,"detection",{},"test-key")
        self.assertIs(answer["pred"],False)
        self.assertNotIn("hidden",json.dumps(answer))


if __name__=="__main__":
    main()
