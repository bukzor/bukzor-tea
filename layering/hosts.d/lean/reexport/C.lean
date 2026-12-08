module
import B
-- C names A, which it does not import
public def C.debt : Nat := A.amount + B.iou
