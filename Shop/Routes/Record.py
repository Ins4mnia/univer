from fastapi import APIRouter, HTTPException, status
from Models.Record import Report
from typing import List

report_router = APIRouter()

@report_router.post("/")
async def create_report(report: Report) -> dict:
    await report.create()
    return {"message": "Report created successfully"}

@report_router.get("/", response_model=List[Report])
async def get_all_reports() -> List[Report]:
    reports = await Report.find_all().to_list()
    return reports

@report_router.get("/{id}", response_model=Report)
async def get_report(id: str) -> Report:
    report = await Report.get(id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report

@report_router.put("/{id}")
async def update_report(id: str, report_data: Report) -> dict:
    report = await Report.get(id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    await report.update({"$set": report_data.dict(exclude_unset=True)})
    return {"message": "Report updated successfully"}

@report_router.delete("/{id}")
async def delete_report(id: str) -> dict:
    report = await Report.get(id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    await report.delete()
    return {"message": "Report deleted successfully"}

@report_router.delete("/")
async def delete_all_reports() -> dict:
    await Report.delete_all()
    return {"message": "All reports deleted successfully"}
