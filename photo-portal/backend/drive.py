from googleapiclient.discovery import build
from google.oauth2 import service_account

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

def get_service():
    creds = service_account.Credentials.from_service_account_file(
        "service_account.json",
        scopes=SCOPES
    )

    service = build("drive", "v3", credentials=creds)
    return service


def list_files(folder_id):
    service = get_service()

    query = f"'{folder_id}' in parents and trashed=false"

    results = service.files().list(
        q=query,
        fields="files(id, name, mimeType, thumbnailLink, webViewLink, webContentLink)"
    ).execute()

    files = results.get("files", [])

    folders = []
    images = []

    for f in files:
        mime = f.get("mimeType", "")

        if mime == "application/vnd.google-apps.folder":
            folders.append(f)
        elif mime.startswith("image/"):
            images.append(f)

    return {
    "folders": folders,
    "images": images
}

from googleapiclient.http import MediaIoBaseDownload
import io

def get_image(file_id):
    service = get_service()

    request = service.files().get_media(fileId=file_id)

    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)

    done = False
    while not done:
        status, done = downloader.next_chunk()

    fh.seek(0)
    return fh.read()
