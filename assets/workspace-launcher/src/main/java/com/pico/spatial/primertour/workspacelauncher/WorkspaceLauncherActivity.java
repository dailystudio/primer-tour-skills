package com.pico.spatial.primertour.workspacelauncher;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.ComponentName;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.content.pm.PackageManager;
import android.os.Bundle;
import android.widget.Toast;

import java.io.IOException;
import java.io.InputStream;
import java.util.Base64;

public final class WorkspaceLauncherActivity extends Activity {
    private static final String PRIMER = "com.pico.spatial.primertour";
    private static final ComponentName RECEIVER = new ComponentName(PRIMER, PRIMER + ".platform.LaunchActivity");
    private static final String PROTOCOL = PRIMER + ".workspace_playback_protocol";
    private static final String EDITABLE = "workspace_editable";
    private static final int MAX_BYTES = 48 * 1024;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        try {
            ActivityInfo receiver = getPackageManager().getActivityInfo(
                    RECEIVER, PackageManager.ComponentInfoFlags.of(PackageManager.GET_META_DATA));
            if (receiver.metaData == null || receiver.metaData.getInt(PROTOCOL) < 2) {
                Toast.makeText(this, R.string.update_primer, Toast.LENGTH_LONG).show();
                return;
            }
            Intent intent = new Intent(PRIMER + ".action.PLAY_WORKSPACE")
                    .setComponent(RECEIVER)
                    .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                    .putExtra("workspace_json_base64", readWorkspace())
                    .putExtra(EDITABLE, getIntent().getBooleanExtra(EDITABLE, BuildConfig.WORKSPACE_EDITABLE));
            startActivity(intent);
        } catch (IOException error) {
            Toast.makeText(this, R.string.invalid_workspace, Toast.LENGTH_LONG).show();
        } catch (PackageManager.NameNotFoundException | ActivityNotFoundException | SecurityException error) {
            Toast.makeText(this, R.string.update_primer, Toast.LENGTH_LONG).show();
        } finally {
            finish();
        }
    }

    private String readWorkspace() throws IOException {
        try (InputStream file = getAssets().open("workspace.json")) {
            byte[] json = file.readNBytes(MAX_BYTES + 1);
            if (json.length == 0 || json.length > MAX_BYTES) {
                throw new IOException("Workspace JSON must be 1–48 KiB");
            }
            return Base64.getEncoder().encodeToString(json);
        }
    }
}
