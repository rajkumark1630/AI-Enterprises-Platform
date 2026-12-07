class ApprovalManager:

    def __init__(self):
        self.pending_requests = {}

    def request_approval(self, action, reason):

        request_id = str(len(self.pending_requests) + 1)

        request = {
            "request_id": request_id,
            "action": action,
            "reason": reason,
            "status": "pending"
        }

        self.pending_requests[request_id] = request

        return {
            "message": "Human approval required",
            "approval": request
        }

    def approve_request(self, request_id):

        request = self.pending_requests.get(request_id)

        if request is None:
            return {
                "status": "error",
                "message": "Request not found"
            }

        if request["status"] != "pending":
            return {
                "status": "error",
                "message": "Request already processed"
            }

        request["status"] = "approved"

        return {
            "status": "success",
            "message": "Request approved",
            "request": request
        }

    def reject_request(self, request_id):

        request = self.pending_requests.get(request_id)

        if request is None:
            return {
                "status": "error",
                "message": "Request not found"
            }

        if request["status"] != "pending":
            return {
                "status": "error",
                "message": "Request already processed"
            }

        request["status"] = "rejected"

        return {
            "status": "success",
            "message": "Request rejected",
            "request": request
        }