#mhk_live_O4PcLB6uh7FBUQtjbsyr15HiuWqaNIraaMJGDlK76jvm4jRzH10CleK4MKzq2zWAGEgK8wYEKrKnmu99

import { Client } from "magic-hour";

const client = new Client({ token: process.env.MAGIC_HOUR_API_KEY });

const result = await client.v1.faceSwapPhoto.generate({
  assets: {
    sourceFilePath: "https://raw.githubusercontent.com/runshouse/Sample_Assets/main/tomcruise.png",
    targetFilePath: "https://raw.githubusercontent.com/runshouse/Sample_Assets/main/tomcruise.png",
  },
  name: "My Face Swap",
  waitForCompletion: true,
  downloadOutputs: true,
  downloadDirectory: ".",
});

console.log(`✅ Face swap complete!`);
console.log(`Status: ${result.status}`);
console.log(`Downloaded to: ${result.downloadedPaths}`);
